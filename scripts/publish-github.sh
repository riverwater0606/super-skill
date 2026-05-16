#!/usr/bin/env bash
set -euo pipefail

OWNER="${OWNER:-riverwater0606}"
REPO="${REPO:-super-skill}"
REMOTE="https://github.com/${OWNER}/${REPO}.git"
VERSION="${VERSION:-v1.0.0-rc.1}"

PUBLIC_REPOS_TO_PRIVATE=(
  "rork-psi-g-meditation---spiritual-guidance-app3"
  "444"
  "rork-global-meditation---spiritual-guidance-app-clone444"
  "world-meditation-v2"
  "rork-global-meditation---spiritual-guidance-app-clone444-clone"
)

need_token() {
  if [[ -z "${GITHUB_TOKEN:-}" ]]; then
    echo "GITHUB_TOKEN is required for GitHub REST calls." >&2
    echo "Create a fine-grained token with repo administration/content access, then run:" >&2
    echo "  GITHUB_TOKEN=... scripts/publish-github.sh" >&2
    exit 1
  fi
}

api() {
  local method="$1"
  local path="$2"
  local body="${3:-}"
  if [[ -n "$body" ]]; then
    curl -fsS \
      -X "$method" \
      -H "Accept: application/vnd.github+json" \
      -H "Authorization: Bearer ${GITHUB_TOKEN}" \
      -H "X-GitHub-Api-Version: 2022-11-28" \
      -d "$body" \
      "https://api.github.com${path}"
  else
    curl -fsS \
      -X "$method" \
      -H "Accept: application/vnd.github+json" \
      -H "Authorization: Bearer ${GITHUB_TOKEN}" \
      -H "X-GitHub-Api-Version: 2022-11-28" \
      "https://api.github.com${path}"
  fi
}

ensure_clean() {
  if [[ -n "$(git status --porcelain)" ]]; then
    echo "Working tree must be clean before publishing." >&2
    git status --short >&2
    exit 1
  fi
}

make_existing_repos_private() {
  for name in "${PUBLIC_REPOS_TO_PRIVATE[@]}"; do
    echo "Making ${OWNER}/${name} private..."
    api PATCH "/repos/${OWNER}/${name}" '{"private":true}' >/dev/null
  done
}

ensure_public_repo() {
  echo "Ensuring ${OWNER}/${REPO} exists as public..."
  if api GET "/repos/${OWNER}/${REPO}" >/dev/null 2>&1; then
    api PATCH "/repos/${OWNER}/${REPO}" \
      '{"private":false,"description":"A Codex operator skill for hands-off routing, approval gates, and verification-driven execution.","homepage":"","has_issues":true,"has_projects":false,"has_wiki":false}' >/dev/null
  else
    api POST "/user/repos" \
      "{\"name\":\"${REPO}\",\"private\":false,\"description\":\"A Codex operator skill for hands-off routing, approval gates, and verification-driven execution.\",\"has_issues\":true,\"has_projects\":false,\"has_wiki\":false}" >/dev/null
  fi
}

push_repo() {
  echo "Pushing repository..."
  local auth_header
  auth_header="$(printf 'x-access-token:%s' "${GITHUB_TOKEN}" | base64 | tr -d '\n')"
  git remote remove origin >/dev/null 2>&1 || true
  git remote add origin "$REMOTE"
  git -c "http.https://github.com/.extraHeader=Authorization: Basic ${auth_header}" push -u origin main
  git tag -f "$VERSION"
  git -c "http.https://github.com/.extraHeader=Authorization: Basic ${auth_header}" push -f origin "$VERSION"
}

create_release() {
  local tarball="../super-skill-${VERSION}.tar.gz"
  echo "Creating release archive ${tarball}..."
  git archive --format=tar.gz --prefix="super-skill-${VERSION}/" -o "$tarball" HEAD

  echo "Creating GitHub release ${VERSION}..."
  local release_json
  release_json="$(api POST "/repos/${OWNER}/${REPO}/releases" "$(cat <<JSON
{
  "tag_name": "${VERSION}",
  "name": "Super Skill ${VERSION}",
  "body": "$(python3 - <<'PY'
from pathlib import Path
import json
text = Path("RELEASE_NOTES.md").read_text(encoding="utf-8")
print(json.dumps(text)[1:-1])
PY
)",
  "draft": false,
  "prerelease": true
}
JSON
)")"

  local upload_url
  upload_url="$(python3 -c 'import json, sys; print(json.load(sys.stdin)["upload_url"].split("{", 1)[0])' <<<"$release_json")"

  curl -fsS \
    -X POST \
    -H "Authorization: Bearer ${GITHUB_TOKEN}" \
    -H "Content-Type: application/gzip" \
    --data-binary "@${tarball}" \
    "${upload_url}?name=$(basename "$tarball")" >/dev/null
}

main() {
  need_token
  ensure_clean
  make_existing_repos_private
  ensure_public_repo
  push_repo
  create_release
  echo "Published: https://github.com/${OWNER}/${REPO}"
}

main "$@"
