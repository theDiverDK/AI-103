# Code Interpreter example

Requires Python 3.9 or newer and an OpenAI API key.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Set `OPENAI_API_KEY` in `.env` next to the script. A blank `.env` is provided
locally; if cloning the repository, copy `.env.example` to `.env` first.
Optionally change `OPENAI_MODEL` (defaults to `gpt-4.1`).

```sh
python code_interpreter.py
```

The script loads `.env` from its own directory, asks for the square root of -16,
requires the hosted Code Interpreter tool, and prints the answer followed by
the generated Python code from each Code Interpreter call.
Existing environment variables take precedence over `.env` values.
The API request and hosted tool use your OpenAI account billing.

See the [official OpenAI Code Interpreter documentation](https://developers.openai.com/api/docs/guides/tools-code-interpreter).
