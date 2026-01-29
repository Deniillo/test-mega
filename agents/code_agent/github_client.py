import os
import subprocess
from github import Github


class GitHubClient:
    def __init__(self, repo_name: str):
        token = os.environ.get("GITHUB_TOKEN")
        if not token:
            raise RuntimeError("GITHUB_TOKEN is not set")

        self.client = Github(token)
        self.repo = self.client.get_repo(repo_name)

    def get_issue(self, issue_id: int):
        return self.repo.get_issue(number=issue_id)

    def comment_issue(self, issue, text: str):
        issue.create_comment(text)

    def commit_all(self, message: str):
        subprocess.run(["git", "add", "."], check=True)
        subprocess.run(["git", "commit", "-m", message], check=True)
