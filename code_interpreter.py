"""Run a math question using OpenAI's hosted Code Interpreter tool."""

import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI


def main() -> None:
    load_dotenv(Path(__file__).with_name(".env"))
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise SystemExit("Set OPENAI_API_KEY in the .env file next to code_interpreter.py.")

    model_deployment = os.getenv("OPENAI_MODEL", "gpt-4.1")
    with OpenAI(api_key=api_key) as client:
        response = client.responses.create(
            model=model_deployment,
            instructions=(
                "You are an AI assistant that provides information. "
                "Use the python tool to run code for math problems."
            ),
            input="What is the square root of -16?",
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            # Require a tool call even for this simple calculation.
            tool_choice="required",
        )
        print("Result:")
        print(response.output_text)

        print("\nGenerated Python code:")
        code_calls = [item for item in response.output if item.type == "code_interpreter_call"]
        if not code_calls:
            print("No Code Interpreter code was returned.")
        for index, call in enumerate(code_calls, start=1):
            print(f"\n--- Code Interpreter call {index} ---")
            print(call.code or "No code was returned for this call.")


if __name__ == "__main__":
    main()
