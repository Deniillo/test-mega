import re


class PullRequestManager:
    def __init__(self, github_client):
        self.github = github_client

    def get_current_iteration(self, issue) -> int:
        """
        Определяем текущую итерацию по PR body или комментариям.
        """
        prs = self.github.repo.get_pulls(state="open", sort="created", direction="desc")

        for pr in prs:
            if f"Issue: #{issue.number}" in (pr.body or ""):
                match = re.search(r"Iteration:\s*(\d+)", pr.body or "")
                if match:
                    return int(match.group(1))

        return 0

    def create_or_update_pr(self, issue, iteration: int):
        branch_name = f"auto/issue-{issue.number}"
        title = f"[auto] {issue.title}"
        body = f"""\
Issue: #{issue.number}
Iteration: {iteration}

This PR was generated automatically by Code Agent.
"""

        self._ensure_branch(branch_name)

        prs = self.github.repo.get_pulls(state="open", head=branch_name)
        prs = list(prs)

        if prs:
            pr = prs[0]
            pr.edit(title=title, body=body)
        else:
            self.github.repo.create_pull(
                title=title,
                body=body,
                head=branch_name,
                base="main",
            )

    def _ensure_branch(self, branch_name: str):
        import subprocess

        subprocess.run(["git", "checkout", "-B", branch_name], check=True)
