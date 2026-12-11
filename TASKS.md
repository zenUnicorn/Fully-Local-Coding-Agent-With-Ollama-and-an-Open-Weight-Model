# Five tasks to test your local agent

Run them in order, in a fresh OpenCode session each (or type `/new` between them).
Review the diff with `git diff` after each one, then commit or restore.

1. **Explain**
   > Explain what cart.py does and how the total is calculated. Don't change anything.

2. **Write tests**
   > Add pytest tests for apply_discount in tests/test_cart.py, including the edge cases 0, 100 and invalid values. Run the tests when you're done.

3. **Fix a failing test**
   > One test in tests/test_cart.py is failing. Run the tests, find the bug in cart.py and fix it. Don't change the tests.

4. **Refactor**
   > Refactor format_receipt in cart.py so each line is built by a small helper function. Keep the output exactly the same and run the tests.

5. **Small multi-file feature**
   > Add sales tax. Put a TAX_RATE of 0.08 in config.py, apply it in total() after the discount and before shipping, show a "Tax" line in format_receipt, and add tests for it. Run the tests when you're done.
