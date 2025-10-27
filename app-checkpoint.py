import jiwer
import json
# Change the name to match your actual file
from final_pro import transcribe_audio, extract_recipe_enhanced, rag_query_chef

# 1️⃣ SPEECH / AUDIO TRANSCRIPTION ACCURACY
def test_whisper_accuracy(audio, reference_text):
    predicted = transcribe_audio(audio)
    transformation = jiwer.Compose([
        jiwer.ToLowerCase(),
        jiwer.RemovePunctuation(),
        jiwer.RemoveMultipleSpaces(),
        jiwer.Strip()
    ])
    wer = jiwer.wer(reference_text, predicted, truth_transform=transformation, hypothesis_transform=transformation)
    print(f"🎧 Whisper Transcription Accuracy: {round((1 - wer) * 100, 2)}% (WER={wer:.3f})")

# 2️⃣ RECIPE EXTRACTION ACCURACY
def test_recipe_extraction_accuracy(transcript, reference_json):
    result = extract_recipe_enhanced(transcript, "Test Dish")

    true_ingredients = set(reference_json["ingredients"])
    pred_ingredients = set(result["ingredients"])
    intersection = len(true_ingredients & pred_ingredients)
    precision = intersection / len(pred_ingredients) if pred_ingredients else 0
    recall = intersection / len(true_ingredients) if true_ingredients else 0
    f1 = 2 * (precision * recall) / (precision + recall + 1e-8)

    print(f"🥣 Recipe Extraction F1: {f1*100:.2f}% | Precision: {precision*100:.2f}% | Recall: {recall*100:.2f}%")

# 3️⃣ RAG RESPONSE ACCURACY
def test_rag_accuracy(recipe, questions_and_answers):
    correct = 0
    total = len(questions_and_answers)
    for q, expected in questions_and_answers.items():
        response = rag_query_chef(q)
        if expected.lower() in response.lower():
            correct += 1
    acc = correct / total * 100
    print(f"🧠 RAG Query Accuracy: {acc:.2f}% ({correct}/{total})")

# Example usage:
if __name__ == "_main_":
    # (1) Whisper Accuracy
    test_whisper_accuracy("sample_audio.mp3", "this is the correct reference text")

    # (2) Recipe Extraction
    with open("ground_truth_recipe.json") as f:
        ref_recipe = json.load(f)
    transcript_text = open("sample_transcript.txt").read()
    test_recipe_extraction_accuracy(transcript_text, ref_recipe)

    # (3) RAG
    sample_recipe = ref_recipe  # could be same JSON
    qa_pairs = {
        "What oil is used?": "Groundnut Oil",
        "When do we add onions?": "after heating oil"
    }
    test_rag_accuracy(sample_recipe, qa_pairs)