package pkgtests

import (
	"strings"
	"testing"
)

// The quality kernel is one page: its body stays within a word limit.
func TestQualityKernelBodyWithinWordLimit(t *testing.T) {
	const maxWords = 1500 // a ceiling, not a target
	text := readRoot(t, "skills/efiongs-fomo-quality/SKILL.md")
	_, body, ok := strings.Cut(text, "\n---\n")
	if !ok {
		t.Fatal("SKILL.md has no front matter end")
	}
	if words := len(strings.Fields(body)); words > maxWords {
		t.Errorf("efiongs-fomo-quality body is %d words, over %d. Shorten it; raising the limit is the owner's decision.", words, maxWords)
	}
}
