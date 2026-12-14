#!/bin/sh
# Reports that a pin stopped, for both pin workflows: one open issue per suite tag, titled
# "Pin of suite <tag> stopped" (a second stop for the tag comments on it), and, when a pin PR exists, one
# comment on it with the owner's review request. The owner's GitHub-to-Linear sync carries the issue into FOMO.
# Environment: GH_TOKEN, GH_REPO, OWNER, TAG, STEP, REASON; optional PR (number) and SHA (the PR head judged).
set -eu

title="Pin of suite ${TAG} stopped"
marker="<!-- pin-stop:${SHA:-none}:${STEP} -->"
body="${marker}
Pin of suite \`${TAG}\` stopped at: ${STEP}.

Reason: ${REASON}"
[ -n "${PR:-}" ] && body="${body}

Pull request: #${PR}"
[ -n "${RUN_URL:-}" ] && body="${body}

Run: ${RUN_URL}"

if [ -n "${PR:-}" ]; then
  if gh api --paginate "repos/${GH_REPO}/issues/${PR}/comments" --jq '.[].body' | grep -qF -- "$marker"; then
    echo "Already reported for this commit and step: nothing more to say."
    exit 0
  fi
  gh api -X POST "repos/${GH_REPO}/issues/${PR}/comments" -f body="${body}

@${OWNER}: please review this pull request." >/dev/null
  gh api -X POST "repos/${GH_REPO}/pulls/${PR}/requested_reviewers" -f "reviewers[]=${OWNER}" >/dev/null \
    || echo "::warning::could not request a review from ${OWNER}"
fi

existing=$(gh issue list --state open --search "\"${title}\" in:title" --json number,title \
  | jq -r --arg t "$title" '[.[] | select(.title == $t)][0].number // empty')
if [ -n "$existing" ]; then
  gh issue comment "$existing" --body "$body"
else
  gh issue create --title "$title" --assignee "$OWNER" --body "$body"
fi
