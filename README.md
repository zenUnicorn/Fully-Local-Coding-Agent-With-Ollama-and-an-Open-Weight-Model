# Local coding agent demo.

A tiny Python project for testing a fully local coding agent: [OpenCode](https://opencode.ai) running on an open-weight model through [Ollama](https://ollama.com).

It has one deliberate bug, so one test fails out of the box. That's the point: task 3 in `TASKS.md` asks the agent to find and fix it.

## Setup

1. Install [Ollama](https://ollama.com/download) and pull the model:

   ```bash
   ollama pull qwen3-coder:30b
   ```

2. Create a version of the model with a 32k context window, using the included `Modelfile`:

   ```bash
   ollama create qwen3-coder-32k -f Modelfile
   ```

3. Install OpenCode and pytest:

   ```bash
   npm install -g opencode-ai
   pip install -r requirements.txt
   ```

4. Make this folder a git repository, so you can review and undo every change:

   ```bash
   git init && git add . && git commit -m "Starting point"
   ```

5. Start the agent from this folder:

   ```bash
   opencode
   ```

`opencode.json` already points OpenCode at Ollama, and `AGENTS.md` gives the agent the project rules.

## Check the starting point

```bash
python -m pytest -q
```

You should see `1 failed, 5 passed`.

## The tasks

See [`TASKS.md`](TASKS.md) for five tasks of rising difficulty, from explaining code to adding a small feature across several files.

## Using a different model

Change `qwen3-coder:30b` in `Modelfile`, recreate the model, and update the model name in `opencode.json` if you give it a different name.
