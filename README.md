# AI-Based Recipe Instruction Framework

A Python evaluation toolkit for exploring speech-to-text transcription, structured recipe extraction, and recipe question answering.

[Setup guide](docs/SETUP.md) · [Evaluation reference](docs/EVALUATION.md) · [Contributing](CONTRIBUTING.md)

## Overview

The broader project explores how spoken cooking content can support structured recipes and conversational assistance. This public repository currently focuses on the evaluation layer: comparing transcriptions against reference text, measuring ingredient extraction, and checking expected answer phrases.

## Evaluation areas

| Area | Implemented evaluation approach |
| --- | --- |
| Audio transcription | Word error rate (WER) against a reference transcription |
| Ingredient extraction | Set-based precision, recall, and F1 against reference ingredients |
| Recipe questions | Case-insensitive expected-phrase matching in generated answers |

These helpers support inspecting model outputs; they do not establish benchmark results or validate cooking advice. See the [metric definitions and limitations](docs/EVALUATION.md).

## Current scope

This is an evaluation-stage repository. Running the evaluations requires the original `final_pro.py` application module, its model configuration, and matching reference data, which are not included in this checkout. An interactive assistant demo is not yet available here. Existing execution issues and restoration requirements are documented in the [setup guide](docs/SETUP.md).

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
