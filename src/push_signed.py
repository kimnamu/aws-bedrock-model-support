#!/usr/bin/env python3
"""Commit the staged changes to GitHub through the GraphQL createCommitOnBranch mutation.

GitHub signs commits made this way, so main can require signed commits: the data job
keeps pushing while unsigned pushes (the retired outside collector) are refused.
The commit lands on the remote only; run `git pull --rebase --autostash` afterwards.
Token: GH_TOKEN, else `gh auth token`. Stdlib only.
usage: python3 src/push_signed.py "commit headline"   (BRANCH=main by default)
"""
import base64, json, os, subprocess, sys, urllib.request

REPO = "kimnamu/aws-bedrock-model-support"
MUTATION = "mutation($input: CreateCommitOnBranchInput!) { createCommitOnBranch(input: $input) { commit { oid } } }"


def git(*a, raw=False):
    out = subprocess.run(["git", *a], capture_output=True, check=True).stdout
    return out if raw else out.decode()


def token():
    if os.environ.get("GH_TOKEN"):
        return os.environ["GH_TOKEN"]
    for gh in ("gh", os.path.expanduser("~/.local/bin/gh"), "/opt/homebrew/bin/gh"):  # cron has a short PATH
        try:
            return subprocess.run([gh, "auth", "token"], capture_output=True, text=True, check=True).stdout.strip()
        except (OSError, subprocess.CalledProcessError):
            pass
    sys.exit("push_signed: no GitHub token")


def changes():
    adds, dels = [], []
    for line in git("diff", "--cached", "--name-status", "--no-renames").splitlines():
        status, path = line.split("\t", 1)
        if status == "D":
            dels.append({"path": path})
        else:
            adds.append({"path": path, "contents": base64.b64encode(git("show", f":{path}", raw=True)).decode()})
    return adds, dels


def main():
    adds, dels = changes()
    if not adds and not dels:
        print("push_signed: nothing staged")
        return 0
    branch = os.environ.get("BRANCH", "main")
    head = os.environ.get("EXPECTED_HEAD") or git("rev-parse", "HEAD").strip()
    body = {"query": MUTATION, "variables": {"input": {
        "branch": {"repositoryNameWithOwner": REPO, "branchName": branch},
        "message": {"headline": sys.argv[1]}, "expectedHeadOid": head,
        "fileChanges": {"additions": adds, "deletions": dels}}}}
    req = urllib.request.Request("https://api.github.com/graphql", data=json.dumps(body).encode(),
                                 headers={"Authorization": "bearer " + token(), "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        res = json.load(r)
    if res.get("errors") or not (res.get("data") or {}).get("createCommitOnBranch"):
        sys.exit(f"push_signed: {res.get('errors')}")  # e.g. expectedHeadOid is behind: the caller pulls and retries
    print(f"push_signed: {branch} {res['data']['createCommitOnBranch']['commit']['oid'][:8]}, {len(adds)} changed, {len(dels)} deleted")
    return 0


if __name__ == "__main__":
    sys.exit(main())
