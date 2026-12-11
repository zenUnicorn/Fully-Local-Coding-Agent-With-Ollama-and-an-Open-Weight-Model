# Project rules

This is a small Python shopping cart used to test a local coding agent.

## Commands
- Run all tests: `python -m pytest -q`
- Run tests after every code change, and before saying a task is done.

## Code style
- Python 3.10+, standard library only.
- Keep functions small. Add a short docstring to any new function.
- Settings live in `config.py`. Don't hard-code prices or rates in `cart.py`.

## Rules
- Fix the code, not the tests, unless a test is clearly wrong. If you think a test is wrong, say so and stop.
- Don't add new dependencies.
- Don't touch files outside this folder.
