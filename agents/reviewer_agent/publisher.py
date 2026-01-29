import os
from github import Github


def publish_review(text: str):
    token = os.environ["GITHUB_TOKEN"]
    repo_name = os.environ["GITHUB_REPOSITORY"]
    pr_number = int(os.environ["GITHUB_REF"].split("/")[-1])

    gh = Github(token)
    repo = gh.get_repo(repo_name)
    pr = repo.get_pull(pr_number)

    pr.create_issue_comment(text)
