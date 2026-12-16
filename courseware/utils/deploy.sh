#!/usr/bin/env bash
set -euo pipefail

# Deploy one delivery of the course from the committed `main` of this repository to its course repo,
# COURSE_ORG/COURSE_REPO:
#
#   1. build the class zip (release.sh), github-fundamentals-and-copilot.zip, which students extract to
#      $HOME\copilot-class;
#   2. create or refresh the course repo: the whole repository as one commit on main;
#   3. publish the class zip as the course repo's release RELEASE_TAG ("GitHub Fundamentals and Copilot"), and delete
#      every other release and tag;
#   4. start the validations workflow when the commit is new;
#   5. print the repo URL, its commit and release counts, and the zip path.
#
# There is no other repo. The four demos run in each demo's live/ folder from the class zip, and
# students get the zip from the instructor: an Enterprise Managed User account can't fork or join a
# repository outside its enterprise.
#
# The course repo always holds exactly one commit on main, with the message COMMIT_MESSAGE. A missing
# repo is created, an outdated one is replaced with a fresh single commit (force push), and one whose
# single commit already matches (same files, same message) is left alone. The commit is authored and
# committed under your own git identity (user.name / user.email) and carries no trailers. Branches
# other than main are reported, never deleted.
#
# Usage:
#   COURSE_ORG=my-org COURSE_REPO=20261216_github-fundamentals-and-copilot bash courseware/utils/deploy.sh
#
# Optional overrides, with defaults: ZIP_OUT=$PWD/github-fundamentals-and-copilot.zip, COMMIT_MESSAGE="initial commit",
# VISIBILITY=private (if the script creates the repo; an existing repo keeps its visibility),
# RELEASE_TAG=class-files.

: "${COURSE_ORG:?Set COURSE_ORG to the GitHub organization (or user) that owns the course repo}"
: "${COURSE_REPO:?Set COURSE_REPO to the course repo name for this delivery}"
ZIP_OUT=${ZIP_OUT:-$PWD/github-fundamentals-and-copilot.zip}
COMMIT_MESSAGE=${COMMIT_MESSAGE:-initial commit}
VISIBILITY=${VISIBILITY:-private}
RELEASE_TAG=${RELEASE_TAG:-class-files}
ZIP_NAME=github-fundamentals-and-copilot.zip
SRC=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)
repo="$COURSE_ORG/$COURSE_REPO"

die() { echo "deploy: $*" >&2; exit 1; }

case "$VISIBILITY" in public | private) ;; *) die "VISIBILITY must be public or private" ;; esac
[ -n "$COMMIT_MESSAGE" ] || die "COMMIT_MESSAGE is empty"
[ "$(basename -- "$ZIP_OUT")" = "$ZIP_NAME" ] || die "ZIP_OUT must name a file called $ZIP_NAME"
for tool in git gh tar uv; do command -v "$tool" >/dev/null || die "missing tool: $tool"; done
gh auth status >/dev/null 2>&1 || die "sign in first with: gh auth login"
[ -d "$(dirname -- "$ZIP_OUT")" ] || die "the folder for ZIP_OUT doesn't exist: $(dirname -- "$ZIP_OUT")"

# Pin author and committer to your git identity, so nothing in the environment can put another name on
# a deploy commit.
name=$(git -C "$SRC" config user.name || true)
email=$(git -C "$SRC" config user.email || true)
[ -n "$name" ] && [ -n "$email" ] || die "set git user.name and user.email first"
if printf '%s %s' "$name" "$email" | grep -qiE 'claude|anthropic'; then die "refusing to commit as $name"; fi
export GIT_AUTHOR_NAME="$name" GIT_AUTHOR_EMAIL="$email" GIT_COMMITTER_NAME="$name" GIT_COMMITTER_EMAIL="$email"

src_sha=$(git -C "$SRC" rev-parse --short main)
if [ -n "$(git -C "$SRC" status --porcelain)" ]; then
  echo "Note: uncommitted changes in this repository are not deployed; deploying main at $src_sha." >&2
fi

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

repo_exists() { gh repo view "$1" --json name >/dev/null 2>&1; }
repo_field() { gh repo view "$1" --json "$2" --jq ".$2"; }

# Step 1: the class zip.
build_zip() {
  bash "$SRC/courseware/utils/release.sh" "$ZIP_OUT" >/dev/null
  echo "class zip: $ZIP_OUT (main at $src_sha)"
}

# Step 2: make the current directory's files the single commit on the repo's main. Creates the repo
# if it's missing, force-pushes if its main is anything other than that one commit, and leaves it
# alone otherwise. Sets published=yes when it created or replaced main.
publish() {
  local current="" others
  published=no
  git init -q -b main
  git config core.autocrlf false
  git add -A
  git commit -q -m "$COMMIT_MESSAGE"
  [ "$(git log -1 --format='%an <%ae>|%cn <%ce>')" = "$name <$email>|$name <$email>" ] ||
    die "commit identity is not $name"
  [ -z "$(git log -1 --format='%(trailers)')" ] || die "commit has trailers"

  if ! repo_exists "$repo"; then
    gh repo create "$repo" --"$VISIBILITY" --source . --push >/dev/null
    published=yes
    echo "$repo: created from main ($src_sha)"
  else
    if [ "$(repo_field "$repo" isEmpty)" = false ] &&
      [ "$(gh api "repos/$repo/commits?sha=main&per_page=2" --jq length 2>/dev/null || echo 0)" = 1 ]; then
      current=$(gh api "repos/$repo/commits/main" --jq '.commit.tree.sha + " " + .commit.message' 2>/dev/null || true)
    fi
    if [ "$current" = "$(git rev-parse 'HEAD^{tree}') $COMMIT_MESSAGE" ]; then
      echo "$repo: main is already one commit matching main ($src_sha)"
    else
      git remote add origin "https://github.com/$repo.git"
      git push -q --force origin main
      gh repo edit "$repo" --default-branch main >/dev/null
      published=yes
      echo "$repo: main replaced with one commit from main ($src_sha)"
    fi
  fi

  others=$(gh api "repos/$repo/branches" --jq '.[].name' 2>/dev/null | grep -vx main || true)
  if [ -n "$others" ]; then
    echo "WARNING: $repo has branches besides main:" $others >&2
  fi
}

# Step 3: the class zip as the release RELEASE_TAG on main. A new or replaced commit gets a new
# release (the old release and its tag are deleted first); otherwise an existing release that holds
# the zip is left alone. Then every other release and tag is deleted.
publish_release() {
  local tag
  if [ "$published" = no ] &&
    gh release view "$RELEASE_TAG" -R "$repo" --json assets --jq '.assets[].name' 2>/dev/null | grep -qx "$ZIP_NAME"; then
    echo "$repo: release $RELEASE_TAG already holds $ZIP_NAME"
  else
    gh release delete "$RELEASE_TAG" -R "$repo" --cleanup-tag --yes >/dev/null 2>&1 || true
    gh release create "$RELEASE_TAG" "$ZIP_OUT" -R "$repo" --target main --latest \
      --title "GitHub Fundamentals and Copilot" --notes "The course materials and lab folders for this class." >/dev/null
    echo "$repo: published $ZIP_NAME in release $RELEASE_TAG"
  fi
  for tag in $(gh release list -R "$repo" --limit 100 --json tagName --jq '.[].tagName'); do
    [ "$tag" = "$RELEASE_TAG" ] && continue
    gh release delete "$tag" -R "$repo" --cleanup-tag --yes >/dev/null
    echo "$repo: deleted release $tag"
  done
  for tag in $(gh api "repos/$repo/tags?per_page=100" --jq '.[].name'); do
    [ "$tag" = "$RELEASE_TAG" ] && continue
    gh api -X DELETE "repos/$repo/git/refs/tags/$tag" >/dev/null
    echo "$repo: deleted tag $tag"
  done
}

# Step 4: the fresh commit shares no history with the one it replaces, so the validations workflow's
# push path filters don't fire; start it by hand. Its concurrency group cancels a run the push did
# start. A brand-new repo can take a few seconds to register the workflow, hence the retries.
start_validations() {
  local attempt
  for attempt in 1 2 3 4 5 6; do
    if gh workflow run validations.yml -R "$repo" --ref main >/dev/null 2>&1; then
      echo "$repo: started the validations workflow (gh run list -R $repo --limit 1)"
      return 0
    fi
    sleep 5
  done
  echo "WARNING: couldn't start the validations workflow on $repo; run: gh workflow run validations.yml -R $repo" >&2
}

deploy_course_repo() {
  local dir="$work/course"
  mkdir -p "$dir"
  git -C "$SRC" -c core.autocrlf=false archive main | tar -x -C "$dir"
  (
    cd "$dir"
    publish
    publish_release
    if [ "$published" = yes ] && [ -f .github/workflows/validations.yml ]; then start_validations; fi
  )
}

build_zip
deploy_course_repo

# Step 5.
echo
commits=$(gh api "repos/$repo/commits?sha=main&per_page=100" --jq length)
releases=$(gh api "repos/$repo/releases?per_page=100" --jq length)
gh repo view "$repo" --json url,visibility \
  --jq "\"\(.url)  \(.visibility | ascii_downcase), $commits commit(s) on main, $releases release(s)\""
echo "class zip: $ZIP_OUT"
