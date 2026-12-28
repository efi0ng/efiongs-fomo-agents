package pkgtests

// No Python in this repository, by the same rule as efiongs-fomo's internal/nopython (which no other module can
// import). Only tracked files count: a review's catching tests in tests/catch are never committed.

import (
	"bytes"
	"io"
	"os"
	"os/exec"
	"path"
	"path/filepath"
	"regexp"
	"slices"
	"strings"
	"testing"
)

var (
	pythonExtensions   = []string{".py", ".pyi", ".pyw", ".ipynb"}
	pythonNames        = []string{"pyproject.toml", "setup.py", "pipfile"}
	pythonRequirements = regexp.MustCompile(`^requirements.*\.txt$`)
	pythonShebang      = regexp.MustCompile(`^#!.*\bpython[0-9.]*\b`)
)

func gitOutput(t *testing.T, dir string, args ...string) string {
	t.Helper()
	cmd := exec.Command("git", append([]string{"-C", dir}, args...)...)
	var stderr bytes.Buffer
	cmd.Stderr = &stderr
	out, err := cmd.Output()
	if err != nil {
		t.Fatalf("git %v: %v: %s", args, err, stderr.String())
	}
	return string(out)
}

// trackedPython names each tracked file of the checkout at dir that is Python.
func trackedPython(t *testing.T, dir string) []string {
	t.Helper()
	var found []string
	for _, file := range strings.Split(gitOutput(t, dir, "ls-files", "-z"), "\x00") {
		if file != "" && isPython(dir, file) {
			found = append(found, file)
		}
	}
	return found
}

func isPython(dir, file string) bool {
	base := strings.ToLower(path.Base(file))
	if slices.Contains(pythonExtensions, path.Ext(base)) || slices.Contains(pythonNames, base) || pythonRequirements.MatchString(base) {
		return true
	}
	f, err := os.Open(filepath.Join(dir, filepath.FromSlash(file)))
	if err != nil {
		return false // a tracked file deleted in the working tree, or a symlink to nothing
	}
	defer f.Close()
	head, _ := io.ReadAll(io.LimitReader(f, 256))
	first, _, _ := bytes.Cut(head, []byte("\n"))
	return pythonShebang.Match(first)
}

func TestRepositoryHasNoPython(t *testing.T) {
	for _, file := range trackedPython(t, root) {
		t.Errorf("%s: no Python in this repository (owner, 16 December 2026): the tools are Go", file)
	}
}

func TestNoPythonRuleNamesEachTrackedPythonFile(t *testing.T) {
	dir := t.TempDir()
	gitOutput(t, dir, "init", "-q")
	write := func(name, text string) {
		t.Helper()
		p := filepath.Join(dir, filepath.FromSlash(name))
		if err := os.MkdirAll(filepath.Dir(p), 0o755); err != nil {
			t.Fatal(err)
		}
		if err := os.WriteFile(p, []byte(text), 0o644); err != nil {
			t.Fatal(err)
		}
	}
	python := map[string]string{
		"a.py": "x = 1\n", "sub/b.PYI": "", "c.pyw": "", "n.ipynb": "{}", "pyproject.toml": "", "setup.py": "",
		"requirements-dev.txt": "", "Pipfile": "", "run": "#!/usr/bin/env python3\n", "tool": "#!/usr/bin/python\n",
	}
	other := map[string]string{"ok.sh": "#!/bin/sh\necho python\n", "notes.txt": "python\n", "requirements.md": ""}
	var want []string
	for name, text := range python {
		write(name, text)
		want = append(want, name)
	}
	for name, text := range other {
		write(name, text)
	}
	gitOutput(t, dir, "add", "-A")
	write("tests/catch/test_untracked.py", "")

	got := trackedPython(t, dir)
	slices.Sort(got)
	slices.Sort(want)
	if !slices.Equal(got, want) {
		t.Errorf("found %v, want %v", got, want)
	}
}
