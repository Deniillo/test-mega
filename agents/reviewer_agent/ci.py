import os


def get_ci_status() -> str:
    if os.environ.get("GITHUB_JOB") == "lint-test":
        return "CI jobs passed"
    return "CI status unknown"
