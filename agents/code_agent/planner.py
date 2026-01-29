from textwrap import dedent


class Planner:
    def __init__(self, llm):
        self.llm = llm

    def build_plan(self, issue) -> dict:
        instructions = dedent(
            """
            You are a senior Python developer.
            Analyze the GitHub Issue and produce a development plan.

            The plan MUST include:
            - Summary of the task
            - List of files to change
            - Description of required code changes
            - Whether tests are needed

            Respond in STRICT JSON.
            """
        )

        input_text = f"""
        Issue title:
        {issue.title}

        Issue body:
        {issue.body}
        """

        response = self.llm.complete(
            instructions=instructions,
            input_text=input_text,
            temperature=0.2,
            max_tokens=800,
        )

        return self._parse_plan(response)

    def _parse_plan(self, raw: str) -> dict:
        import json

        try:
            return json.loads(raw)
        except json.JSONDecodeError as e:
            raise RuntimeError(f"Planner returned invalid JSON:\n{raw}") from e
