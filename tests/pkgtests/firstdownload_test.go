package pkgtests

// The documented first-download line (docs/joining.md) and .github/scripts/fetch-fomo.sh, run against a local HTTP stub.
//
// The line and the script do the same thing: fetch `fomo` of a suite release, refuse it unless its sha256 is the one in
// that release's manifest.json, and run it (the line: `fomo fomo-agents install`) or put it at a path (the script). The
// PowerShell line cannot run here: it is run once on Windows when a suite release has `fomo`.

import (
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"os"
	"os/exec"
	"path/filepath"
	"regexp"
	"runtime"
	"strings"
	"sync"
	"testing"
)

const releases = "https://github.com/efi0ng/efiongs-fomo/releases"

// A fomo that records its arguments.
const good = "#!/bin/sh\nprintf '%s\\n' \"$*\" > \"$FOMO_RECORD\"\n"

// platformKey is the suite's name for this machine; empty where the sh line does not run.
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
		t.Skip("the sh line is for Linux x86-64 and macOS arm64")
	}
	return key
}

func guideBlock(t *testing.T, language string) string {
	t.Helper()
	re := regexp.MustCompile("(?s)```" + language + " first-download\n(.*?)\n```")
	m := re.FindStringSubmatch(readRoot(t, "docs/joining.md"))
	if m == nil {
		t.Fatalf("docs/joining.md has no %s first-download block", language)
	}
	return m[1]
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

type run struct {
	code            int
	stderr          string
	record, scratch string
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

func runLine(t *testing.T, s *stub) run {
	line := strings.ReplaceAll(guideBlock(t, "sh"), releases, s.url)
	dir := t.TempDir()
	scratch := filepath.Join(dir, "tmp")
	if err := os.Mkdir(scratch, 0o755); err != nil {
		t.Fatal(err)
	}
	record := filepath.Join(dir, "record")
	cmd := exec.Command("sh", "-c", line)
	cmd.Dir = dir
	cmd.Env = append(os.Environ(), "TMPDIR="+scratch, "FOMO_RECORD="+record)
	var stderr strings.Builder
	cmd.Stderr = &stderr
	err := cmd.Run()
	return run{exitCode(err), stderr.String(), record, scratch}
}

func entries(t *testing.T, dir string) []os.DirEntry {
	t.Helper()
	e, err := os.ReadDir(dir)
	if err != nil {
		t.Fatal(err)
	}
	return e
}

func exists(path string) bool {
	_, err := os.Stat(path)
	return err == nil
}

func TestTheLineRunsTheFomoWhoseSha256IsTheManifestsAndLeavesNothingBehind(t *testing.T) {
	s := newStub(t, needSh(t))
	s.serve(good, good, true)
	r := runLine(t, s)
	if r.code != 0 {
		t.Fatalf("exit %d: %s", r.code, r.stderr)
	}
	b, err := os.ReadFile(r.record)
	if err != nil {
		t.Fatal(err)
	}
	if got := strings.TrimSpace(string(b)); got != "fomo-agents install" {
		t.Errorf("fomo ran with %q, want %q", got, "fomo-agents install")
	}
	if e := entries(t, r.scratch); len(e) != 0 {
		t.Errorf("left behind: %v", e)
	}
}

func TestTheLineRefusesAFileWhoseSha256IsNotTheManifestsAndRunsNothing(t *testing.T) {
	s := newStub(t, needSh(t))
	s.serve(good, good+"# tampered\n", true)
	r := runLine(t, s)
	if r.code != 2 || !strings.Contains(r.stderr, "refused") {
		t.Errorf("exit %d, stderr %q; want 2 and refused", r.code, r.stderr)
	}
	if exists(r.record) || len(entries(t, r.scratch)) != 0 {
		t.Error("it ran the file or left files behind")
	}
}

func TestTheLineStopsWhenTheSuiteHasNoFomo(t *testing.T) {
	s := newStub(t, needSh(t))
	s.serve(good, good, false)
	r := runLine(t, s)
	if r.code != 2 || !strings.Contains(r.stderr, "has no fomo") || exists(r.record) {
		t.Errorf("exit %d, stderr %q, ran=%v; want 2, has no fomo, not run", r.code, r.stderr, exists(r.record))
	}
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
