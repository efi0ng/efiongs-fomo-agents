// Package pkgtests holds the package's own content tests: rules about its files, run by `go test ./...`.
package pkgtests

import (
	"os"
	"path/filepath"
	"regexp"
	"strings"
	"testing"
)

// root is the repository root; go test runs a package in its own folder.
const root = "../.."

// Every attribute value, whatever the attribute.
var attribute = regexp.MustCompile(`\s[\w:-]+\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>"']+))`)

// A value that leaves the page: a scheme, a // address anywhere in it, or a url.
var leaves = regexp.MustCompile(`(?i)^\s*[a-z][a-z0-9+.-]*:|(?:^|[\s,;=])//|url\s*=|url\(`)
var cssLeaves = regexp.MustCompile(`(?i)@import|url\(`)
var comments = regexp.MustCompile(`(?s)<!--.*?-->`)
var activeContent = regexp.MustCompile(`(?i)<script|<link|<iframe|<object|<embed|<form|<base|<meta[^>]+http-equiv`)
var outsideURL = regexp.MustCompile(`(?i)https?:`)

func readRoot(t *testing.T, path string) string {
	t.Helper()
	b, err := os.ReadFile(filepath.Join(root, filepath.FromSlash(path)))
	if err != nil {
		t.Fatal(err)
	}
	return string(b)
}

func pageWithoutComments(t *testing.T, path string) string {
	t.Helper()
	return comments.ReplaceAllString(readRoot(t, path), "")
}

// attributeValues returns the value of every attribute in the page.
func attributeValues(page string) []string {
	var values []string
	for _, m := range attribute.FindAllStringSubmatchIndex(page, -1) {
		for g := 1; g <= 3; g++ {
			if m[2*g] >= 0 {
				values = append(values, page[m[2*g]:m[2*g+1]])
				break
			}
		}
	}
	return values
}

func assertSelfContained(t *testing.T, page string, allowed func(string) bool) {
	t.Helper()
	if activeContent.MatchString(page) {
		t.Error("the page has active or linked content")
	}
	if outsideURL.MatchString(page) {
		t.Error("the page names an http(s) address")
	}
	values := attributeValues(page)
	if len(values) == 0 {
		t.Error("the page has no attribute values")
	}
	for _, v := range values {
		if leaves.MatchString(v) && !allowed(v) {
			t.Errorf("an attribute value leaves the page: %q", v)
		}
	}
	if cssLeaves.MatchString(page) {
		t.Error("the page's CSS loads from outside")
	}
}

type heading struct{ title, count string }

func headings(page string, re *regexp.Regexp) []heading {
	var found []heading
	for _, m := range re.FindAllStringSubmatch(page, -1) {
		found = append(found, heading{m[1], m[2]})
	}
	return found
}

func titles(found []heading) []string {
	var out []string
	for _, h := range found {
		out = append(out, h.title)
	}
	return out
}

func equal(a, b []string) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if a[i] != b[i] {
			return false
		}
	}
	return true
}

// The owner opens the filled report from a Linear attachment: a script or an outside request in it
// would run or leak on open, so the template stays a plain, self-contained page.
func TestPlanReportTemplateHasItsSectionsInOrderAndIsSelfContained(t *testing.T) {
	sections := []string{
		"What you're agreeing to", "Steps", "Open items", "Cost and your checks",
		"Left out on purpose", "Where to push back", "What changes with this plan", "Other decisions",
	}
	page := pageWithoutComments(t, "skills/efiongs-fomo-refinement/references/plan-report.html")
	found := headings(page, regexp.MustCompile(`<h2>(.+?)(?: <span class="count">(.+?)</span>)?</h2>`))
	if got := titles(found); !equal(got, sections) {
		t.Fatalf("sections = %q, want %q", got, sections)
	}
	counts := map[string]string{}
	for _, h := range found {
		counts[h.title] = h.count
		// every section has its count except the first, a short summary
		if h.title != sections[0] && strings.TrimSpace(h.count) == "" {
			t.Errorf("section %q has no count", h.title)
		}
	}
	for _, old := range []string{"Invariants", "Decisions made for you"} {
		if strings.Contains(page, "<h2>"+old) {
			t.Errorf("old section %q is back", old)
		}
	}
	if strings.Contains(page, "agreeing to <span") {
		t.Error("the first section has a count")
	}
	// one fold in the changes (the low-impact rows) and one in the other decisions
	for _, name := range []string{"What changes with this plan", "Other decisions"} {
		body := page[strings.Index(page, "<h2>"+name):]
		body, _, _ = strings.Cut(body, "</section>")
		if n := strings.Count(body, "<details"); n != 1 {
			t.Errorf("%q has %d folds, want 1", name, n)
		}
	}
	for _, s := range []string{"Medium impact", "High impact"} {
		if !strings.Contains(page, s) {
			t.Errorf("missing %q", s)
		}
	}
	// "shown" only where something is folded; the changes heading counts rows only
	for _, s := range []string{"Steps", "Cost and your checks", "Left out on purpose"} {
		if strings.Contains(counts[s], "shown") {
			t.Errorf("the count of %q says shown", s)
		}
	}
	if strings.Contains(counts["What changes with this plan"], "asked") {
		t.Error("the changes count says asked")
	}
	// a sentence that would read the same in every report
	for _, s := range []string{"read-only reviewer", "Each says first", "Full text:", "Preview:"} {
		if strings.Contains(page, s) {
			t.Errorf("fixed intro %q is back", s)
		}
	}
	if strings.Contains(page, `class="lead"`) || strings.Contains(page, "leadgrid") {
		t.Error("the lead layout is back")
	}
	if !strings.Contains(page, "<style>") {
		t.Error("the page lacks its style")
	}
	wrap := strings.Index(page, `class="svgwrap"`)
	if wrap < 0 {
		t.Fatal("the page lacks its step-flow wrapper")
	}
	if end := strings.Index(page[wrap:], "</div>"); end < 0 || !strings.Contains(page[wrap:wrap+end], "<svg") {
		t.Error("the step-flow wrapper holds no <svg")
	}
	if !strings.Contains(page, "{{PURPOSE}}") {
		t.Error("the page lacks {{PURPOSE}}")
	}
	assertSelfContained(t, page, func(string) bool { return false })
}

// Screenshots are the one allowed source value: embedded data:image/ URIs.
func TestPRReportTemplateHasItsSectionsInOrderAndIsSelfContained(t *testing.T) {
	sections := []string{
		"What's new", "Invariants, as on the cards", "Assumed decisions", "Cost and your checks",
		"Where to push back", "Quality", "Screenshots",
	}
	embeddedImage := regexp.MustCompile(`(?i)^data:image/(png|jpeg|webp);base64,`)
	page := pageWithoutComments(t, "skills/efiongs-fomo-orchestration/references/pr-report.html")
	found := headings(page, regexp.MustCompile(`<h2>(.+?) <span class="count">(.+?)</span></h2>`))
	if got := titles(found); !equal(got, sections) {
		t.Fatalf("sections = %q, want %q", got, sections)
	}
	for _, h := range found {
		if strings.TrimSpace(h.count) == "" {
			t.Errorf("section %q has no count", h.title)
		}
	}
	for _, s := range []string{"read-only reviewer", "Full text:", "Preview:"} {
		if strings.Contains(page, s) {
			t.Errorf("fixed intro %q is back", s)
		}
	}
	if strings.Contains(page, `class="lead"`) || strings.Contains(page, "leadgrid") {
		t.Error("the lead layout is back")
	}
	if !strings.Contains(page, "{{HEAD_COMMIT}}") || !strings.Contains(page, "<style>") {
		t.Error("the page lacks {{HEAD_COMMIT}} or its style")
	}
	assertSelfContained(t, page, embeddedImage.MatchString)
}
