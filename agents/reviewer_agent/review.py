import os

from agents.common.llm import LLMClient
from agents.reviewer_agent.diff import get_pr_diff
from agents.reviewer_agent.ci import get_ci_status
from agents.reviewer_agent.prompts import REVIEW_PROMPT
from agents.reviewer_agent.publisher import publish_review


def main():
    llm = LLMClient()

    issue_body = os.environ.get("GITHUB_EVENT_PATH", "")
    diff = get_pr_diff()
    ci_status = get_ci_status()

    input_text = f"""
Issue:
{issue_body}

Diff:
{diff}

CI:
{ci_status}
"""

    review = llm.complete(
        instructions=REVIEW_PROMPT,
        input_text=input_text,
        temperature=0.2,
        max_tokens=800,
    )

    publish_review(review)


if __name__ == "__main__":
    main()
