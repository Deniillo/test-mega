import argparse

from agents.code_agent.runner import CodeAgentRunner


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True)
    parser.add_argument("--issue-id", required=True, type=int)
    parser.add_argument("--max-iterations", default=5, type=int)

    args = parser.parse_args()

    runner = CodeAgentRunner(
        repo=args.repo,
        issue_id=args.issue_id,
        max_iterations=args.max_iterations,
    )
    runner.run()


if __name__ == "__main__":
    main()
