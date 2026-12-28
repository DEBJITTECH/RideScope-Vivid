# Contributing

1. Create a branch from main. Use synthetic data only.
2. Run `python build.py --demo` and `node test.cjs`. For new metrics, compare SQL and Python independently. For layout changes, verify the affected Power BI pages in Desktop.
3. Review `git status --ignored`, `git diff --cached --stat` and `git diff --cached` before committing. Exclude local paths, user settings, credentials, row exports and unlicensed material.
4. Open a pull request describing the change, test results and any limitations. Submit only material you may license under MIT. Report security issues privately as described in SECURITY.md.
