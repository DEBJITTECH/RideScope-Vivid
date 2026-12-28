# Security policy

Security fixes target the current main branch. This is a local learning project.

## Reporting

Please use [Report a vulnerability](https://github.com/DEBJITTECH/RideScope-Vivid/security/advisories/new) for a private report. Include the commit, affected component, impact and a minimal example with synthetic data. If the private form is unavailable, open an issue asking for a private contact channel without including the vulnerability details. Never post tokens, rider records, local paths or real workbooks.

## Safe operation

- Run the demo with a supported, patched Python release. Run as a normal user. Review scripts before executing them. No credentials are needed for the demo.
- Use only a trusted workbook with the expected layout. The parser checks archive size but does not sandbox arbitrary documents. Keep private inputs outside the checkout.
- The HTML export includes all input rows even when a filter is active. The PBIX, CSV, audit, results, model, caches and screenshots may disclose records or paths. Keep them private. Replacing customer IDs is pseudonymisation, not a guarantee of anonymity.
- Import CSV files explicitly as text when inspecting untrusted fields. The HTML exporter prefixes formula-like fields. The internal CSV is intended for the supplied analysis pipeline.
- Use a disposable PostgreSQL database and a non-admin role with access only to that database. Never put a password in a command, script, connection URL or issue.
- Before every push inspect staged names and diffs. Do not force-add ignored outputs. If a credential is exposed, revoke or rotate it immediately, notify the owner and arrange removal from history and related copies.
