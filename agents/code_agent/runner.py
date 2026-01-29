from agents.code_agent.github_client import GitHubClient
from agents.code_agent.planner import Planner
from agents.code_agent.coder import Coder
from agents.code_agent.pr import PullRequestManager
from agents.common.llm import LLMClient


class CodeAgentRunner:
    def __init__(self, repo: str, issue_id: int, max_iterations: int):
        self.repo_name = repo
        self.issue_id = issue_id
        self.max_iterations = max_iterations

        self.github = GitHubClient(repo)
        self.llm = LLMClient()
        self.planner = Planner(self.llm)
        self.coder = Coder(self.llm)
        self.pr_manager = PullRequestManager(self.github)

    def run(self):
        issue = self.github.get_issue(self.issue_id)

        iteration = self.pr_manager.get_current_iteration(issue)

        if iteration >= self.max_iterations:
            self.github.comment_issue(
                issue,
                f"❌ Max iterations ({self.max_iterations}) reached. Stopping.",
            )
            return

        plan = self.planner.build_plan(issue)
        self.coder.apply_plan(plan)

        self.github.commit_all(f"[auto] Iteration {iteration + 1}")
        self.pr_manager.create_or_update_pr(issue, iteration + 1)
