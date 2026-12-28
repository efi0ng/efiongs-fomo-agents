package pkgtests

// .github/scripts/fetch-fomo.sh, run against a local HTTP stub: it fetches `fomo` of a suite release, refuses it unless
// its sha256 is the one in that release's manifest.json, and puts it at a path.

import (
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"os"
	"os/exec"
	"path/filepath"
	"runtime"
	"strings"
	"sync"
	"testing"
)

// Stands in for a release's fomo; the script copies it and never runs it.
const good = "#!/bin/sh\n"

// platformKey is the suite's name for this machine; empty where the script has no fomo to fetch.
func platformKey() string {
	switch runtime.GOOS + "/" + runtime.GOARCH {
	case "linux/amd64":
		return "linux-amd64"
	case "darwin/arm64":
		return "darwin-arm64"
	}
	return ""
}

func needSh(t *testing.T) string {
	t.Helper()
	key := platformKey()
	if key == "" {
		t.Skip("fetch-fomo.sh is tried on Linux x86-64 and macOS arm64")
	}
	return key
}

type entry struct {
	Name   string `json:"name"`
	Sha256 string `json:"sha256"`
}
type tool struct {
	Version string           `json:"version"`
	Files   map[string]entry `json:"files"`
}

func manifest(key, sha string, withFomo bool) []byte {
	other := strings.Repeat("0", 64)
	tools := map[string]tool{"fomo-agents": {"1.0.0", map[string]entry{key: {"fomo-agents-" + key, other}}}}
	if withFomo {
		files := map[string]entry{}
		for _, k := range []string{"darwin-arm64", "linux-amd64", "windows-amd64"} {
			digest := other
			if k == key {
				digest = sha
			}
			files[k] = entry{"fomo-" + k, digest}
		}
		tools["fomo"] = tool{"0.0.0", files}
	}
	b, err := json.MarshalIndent(map[string]any{"suite": "v0.1.0", "tools": tools}, "", "  ")
	if err != nil {
		panic(err)
	}
	return b
}

// stub is a release server: manifest.json under latest/ and under download/v0.1.0/, and fomo-<key> served as set by the test.
type stub struct {
	url   string
	key   string
	mu    sync.Mutex
	files map[string][]byte
}

func newStub(t *testing.T, key string) *stub {
	s := &stub{key: key, files: map[string][]byte{}}
	server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		path := strings.TrimPrefix(strings.TrimPrefix(r.URL.Path, "/"), "latest/download/")
		path = strings.TrimPrefix(path, "download/v0.1.0/")
		s.mu.Lock()
		body, ok := s.files[path]
		s.mu.Unlock()
		if !ok {
			w.WriteHeader(http.StatusNotFound)
			return
		}
		_, _ = w.Write(body)
	}))
	t.Cleanup(server.Close)
	s.url = server.URL // 127.0.0.1
	return s
}

func (s *stub) serve(listed, served string, withFomo bool) {
	sum := sha256.Sum256([]byte(listed))
	s.mu.Lock()
	defer s.mu.Unlock()
	s.files = map[string][]byte{
		"manifest.json": manifest(s.key, hex.EncodeToString(sum[:]), withFomo),
		"fomo-" + s.key: []byte(served),
	}
}

func exitCode(err error) int {
	if err == nil {
		return 0
	}
	if ee, ok := err.(*exec.ExitError); ok {
		return ee.ExitCode()
	}
	return -1
}

func exists(path string) bool {
	_, err := os.Stat(path)
	return err == nil
}

func runScript(t *testing.T, s *stub, ref string) (int, string, string) {
	dest := filepath.Join(t.TempDir(), "out", "fomo")
	cmd := exec.Command("sh", filepath.Join(root, ".github/scripts/fetch-fomo.sh"), s.url, ref, s.key, dest)
	var stderr strings.Builder
	cmd.Stderr = &stderr
	return exitCode(cmd.Run()), stderr.String(), dest
}

func TestTheScriptPutsTheCheckedFomoAtThePathForATagOrLatest(t *testing.T) {
	s := newStub(t, needSh(t))
	s.serve(good, good, true)
	for _, ref := range []string{"latest", "v0.1.0"} {
		code, stderr, dest := runScript(t, s, ref)
		if code != 0 {
			t.Fatalf("%s: exit %d: %s", ref, code, stderr)
		}
		b, err := os.ReadFile(dest)
		if err != nil || string(b) != good {
			t.Errorf("%s: wrong bytes at the path (%v)", ref, err)
		}
		if info, err := os.Stat(dest); err != nil || info.Mode()&0o111 == 0 {
			t.Errorf("%s: not executable", ref)
		}
	}
}

func TestTheScriptRefusesOtherBytesAndTellsASuiteWithoutFomoApart(t *testing.T) {
	s := newStub(t, needSh(t))
	s.serve(good, "other", true)
	code, stderr, dest := runScript(t, s, "latest")
	if code != 2 || !strings.Contains(stderr, "refused") || exists(dest) {
		t.Errorf("other bytes: exit %d, stderr %q, written=%v; want 2, refused, nothing", code, stderr, exists(dest))
	}
	s.serve(good, good, false)
	code, _, dest = runScript(t, s, "latest")
	if code != 4 || exists(dest) {
		t.Errorf("no fomo: exit %d, written=%v; want 4, nothing", code, exists(dest))
	}
}
