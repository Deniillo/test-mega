import os
from textwrap import dedent


class Coder:
    def __init__(self, llm):
        self.llm = llm

    def apply_plan(self, plan: dict):
        instructions = dedent(
            """
            You are implementing a code change in an existing repository.

            Rules:
            - Follow existing code style
            - Make minimal necessary changes
            - If tests are required, add or update them
            - Do NOT explain the code
            - Output code blocks per file

            Output format:
            FILE: path/to/file.py
            ```python
            <full file content>
            ```
            """
        )

        input_text = f"""
        Development plan:
        {plan}
        """

        response = self.llm.complete(
            instructions=instructions,
            input_text=input_text,
            temperature=0.2,
            max_tokens=2000,
        )

        self._apply_files(response)

    def _apply_files(self, response: str):
        current_file = None
        buffer = []

        for line in response.splitlines():
            if line.startswith("FILE:"):
                if current_file:
                    self._write_file(current_file, buffer)
                current_file = line.replace("FILE:", "").strip()
                buffer = []
            else:
                buffer.append(line)

        if current_file:
            self._write_file(current_file, buffer)

    def _write_file(self, path: str, content: list[str]):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        cleaned = self._strip_code_fences(content)

        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(cleaned))

    @staticmethod
    def _strip_code_fences(lines: list[str]) -> list[str]:
        return [
            line
            for line in lines
            if not line.strip().startswith("```")
        ]
