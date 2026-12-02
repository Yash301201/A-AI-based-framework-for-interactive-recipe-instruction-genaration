# Setup and troubleshooting

Follow the environment commands in the [README](../README.md). Substitute `python3` or the Windows `py` launcher if that is how your system invokes Python.

If PowerShell blocks activation, use the environment interpreter directly without changing execution policy:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements-evaluation.txt
.venv\Scripts\python.exe -m py_compile app-checkpoint.py
```

On Linux/macOS, the equivalent interpreter is `.venv/bin/python`.

## Missing prerequisites

Before actual evaluation, supply:

1. An importable `final_pro.py` implementing the [expected interfaces](EVALUATION.md).
2. Its dependencies, model files or services, credentials if required, and initialization instructions. These cannot be inferred from the caller.
3. Audio and a matching reference transcription, a transcript, ingredient reference JSON, and nonempty question/answer pairs for the recipe.
4. Any recipe indexing or retrieval initialization required by `rag_query_chef`; the evaluation helper does not pass its `recipe` parameter to it.

Do not commit credentials, private recordings, or data you cannot redistribute. This repository defines no application environment variable names.

## Running evaluations

There is currently no working end-to-end run command. `python app-checkpoint.py` first imports the missing application. After restoring it, the example block still checks `_main_` instead of `__main__`, so example evaluations do not execute. The transcription pipeline also needs the correction described in [EVALUATION.md](EVALUATION.md). Address these in a separate reviewed code change before relying on the example.

The example filenames `sample_audio.mp3`, `ground_truth_recipe.json`, and `sample_transcript.txt` are not bundled fixtures. Supply matching files relative to the working directory if using the corrected example.

## Troubleshooting

| Symptom | Next step |
| --- | --- |
| `No module named 'jiwer'` | Install requirements with the same interpreter used to run the script. |
| `No module named 'final_pro'` | Restore the application module; JiWER cannot provide it. |
| No scores printed | Check the example's main guard after satisfying imports. |
| WER transformation error | See the missing word-tokenization transform in the evaluation notes. |
| Missing input file | Supply matching fixtures and check the working directory. |
| Division by zero in question answering | Supply a nonempty question/answer mapping. |

## Dependency scope

The requirements file pins a direct evaluation dependency, not a full transitive lockfile. JiWER 3.0.5 retains the deprecated `truth_transform` keyword used by the script; see its [versioned API source](https://github.com/jitsi/jiwer/blob/v3.0.5/jiwer/measures.py). This pin does not resolve the transform pipeline issue or validate the absent application.
