# AI-Based Recipe Instruction Framework

Evaluation utilities for a project exploring audio transcription, recipe ingredient extraction, and recipe question answering.

## Project status

This checkout contains **an evaluation script, not a runnable cooking assistant**. The imported application module (`final_pro.py`), model configuration, sample audio, and reference datasets are absent. No benchmark results are published. Voice interaction and instruction generation are project goals whose implementations cannot be verified here.

The original Python file is preserved unchanged. See [evaluation notes](docs/EVALUATION.md) for known execution issues before attempting a run.

## Repository contents

| File | Purpose |
| --- | --- |
| `app-checkpoint.py` | Helpers that print transcription WER, ingredient precision/recall/F1, and question-answer substring match rate |
| `requirements-evaluation.txt` | Evaluation dependency only; not the missing application's dependencies |
| [Setup guide](docs/SETUP.md) | Environment commands, missing prerequisites, and troubleshooting |
| [Evaluation notes](docs/EVALUATION.md) | Expected interfaces, metrics, and limitations |
| [Contributing](CONTRIBUTING.md) | Guidelines for reproducible contributions |

## Setup

Install Python 3 and Git, then:

```sh
git clone https://github.com/Yash301201/A-AI-based-framework-for-interactive-recipe-instruction-genaration.git
cd A-AI-based-framework-for-interactive-recipe-instruction-genaration
python -m venv .venv
```

Activate on Linux/macOS:

```sh
source .venv/bin/activate
```

Or on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the evaluation dependency:

```sh
python -m pip install -r requirements-evaluation.txt
```

This does not restore the missing application. Continue with the [setup guide](docs/SETUP.md). A supported Python version matrix and end-to-end installation have not been established.

## Basic validation

```sh
python -m py_compile app-checkpoint.py
git diff --check
```

Compilation checks syntax only; it does not import dependencies or validate model behavior. The helpers print scores without assertions and are not an automated test suite.

## Next steps

Restore the application with its dependency configuration, provide shareable evaluation fixtures, and address the [documented execution issues](docs/EVALUATION.md) in a separate code change. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

No license file is currently included. A license has not been selected as part of this documentation update.
