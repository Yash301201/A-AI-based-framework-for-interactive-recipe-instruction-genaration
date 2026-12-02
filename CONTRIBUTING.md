# Contributing

Read the [README](README.md), [setup guide](docs/SETUP.md), and [evaluation notes](docs/EVALUATION.md). The application and datasets are missing, so distinguish verified behavior from blocked validation.

1. Create a focused feature branch from `main`.
2. Keep documentation changes separate from behavior changes where practical.
3. Verify descriptions against committed code. Supply data, methods, and reproducible commands for new performance claims.
4. Run `python -m py_compile app-checkpoint.py` and `git diff --check`. For code changes, add checks exercising the affected behavior and state their prerequisites.
5. Open a pull request describing the change, validation, and remaining limitations.

Do not commit environments, credentials, model downloads, or private datasets. Small redistributable fixtures should include provenance and usage rights. License selection requires the repository owner's decision.

For bug reports, include the revision, operating system, Python/dependency versions, reproduction steps, expected and observed behavior, and a relevant traceback. Remove secrets and personal data. For evaluation issues, provide a shareable input and explain how its reference was prepared.
