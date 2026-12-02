# Evaluation reference

## Expected application interfaces

The script imports these functions from the absent `final_pro` module. These contracts describe the caller, not a verified implementation.

| Function | Expected behavior at the call site |
| --- | --- |
| `transcribe_audio(audio)` | Accept the audio argument (the example uses a path) and return a transcription string. |
| `extract_recipe_enhanced(transcript, dish_name)` | Return a mapping containing an `ingredients` iterable of hashable values, intended to be ingredient strings. The helper supplies `"Test Dish"` as the dish name. |
| `rag_query_chef(question)` | Return a response string using whatever recipe context the application initialized. |

## Reference inputs

A minimal ingredient reference structure is:

```json
{"ingredients": ["rice", "water", "salt"]}
```

This illustrates the structure only; it is not benchmark data. Match references to the actual recording/transcript. Question/answer pairs form a nonempty mapping from question strings to nonempty expected answer substrings. An empty expected string matches every response.

## Metrics and limitations

### Transcription

`test_whisper_accuracy` requests WER after lowercasing, removing punctuation, collapsing spaces, and stripping whitespace. Its name mentions Whisper, but the actual backend cannot be confirmed without the application.

It prints `(1 - WER) * 100` as accuracy. WER can exceed 1, so this derived score can be negative. Report WER with dataset details when publishing results.

**Known issue:** the custom `jiwer.Compose` returns strings and lacks the final `jiwer.ReduceToListOfListOfWords()` required for word-level evaluation in the pinned version. Add the transform in a separate code fix and verify known reference/hypothesis pairs before trusting the metric. The `truth_transform` keyword is also deprecated in that version.

### Ingredient extraction

`test_recipe_extraction_accuracy` compares ingredient sets using exact equality. Precision, recall, and F1 ignore order and duplicates; case, unit, spelling, or phrasing differences remain mismatches. Cooking steps and quantities are not evaluated separately. Empty predictions or references receive zero precision or recall respectively. F1 uses a small denominator offset.

### Question answering

`test_rag_accuracy` counts case-insensitive expected-substring matches. This lexical match rate does not measure factual correctness, retrieval quality, or cooking safety. Its `recipe` argument is unused. An empty mapping causes division by zero; non-string responses fail as well.

## Execution limitations

- The example checks `__name__ == "_main_"`, while Python's script entry-point value is `"__main__"`.
- Imports require the absent application even when the example is skipped.
- The sample files are absent.
- Helpers print results and return no structured report or assertions.

The original Python file is unchanged by this documentation update.

## Reproducible reporting

Once the application is restored and execution issues are fixed, record the code revision, Python/dependency versions, model configuration, dataset provenance and size, reference preparation, retrieval initialization, and per-example outputs. Keep evaluation references separate from development examples. The current repository establishes no measured results.
