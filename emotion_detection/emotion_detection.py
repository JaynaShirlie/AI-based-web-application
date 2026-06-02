"""Simple emotion detection application (mock Watson NLP behavior).

Provides `emotion_detector` and `application` functions.
"""
from typing import Dict, List


def _simple_emotion_scores(text: str) -> Dict[str, float]:
    """Return simple rule-based emotion scores for the given text.

    This is a deterministic, local substitute for a Watson NLP call used
    for the purposes of the exercise.
    """
    lower = text.lower()
    scores = {
        "joy": 0.0,
        "sadness": 0.0,
        "anger": 0.0,
        "fear": 0.0,
        "disgust": 0.0,
    }
    if "happy" in lower or "joy" in lower or "glad" in lower:
        scores["joy"] = 0.9
    if "sad" in lower or "unhappy" in lower or "down" in lower:
        scores["sadness"] = 0.85
    if "angry" in lower or "mad" in lower or "furious" in lower:
        scores["anger"] = 0.8
    if "scared" in lower or "afraid" in lower or "fear" in lower:
        scores["fear"] = 0.7
    if "disgust" in lower or "gross" in lower:
        scores["disgust"] = 0.6
    # If none detected, return low neutral values
    if all(v == 0.0 for v in scores.values()):
        scores["joy"] = 0.1
    return scores


def application(text: str) -> Dict[str, object]:
    """Legacy application function used for import testing.

    Returns a Watson-like analysis dictionary.
    """
    if text is None:
        raise ValueError("text must not be None")
    scores = _simple_emotion_scores(text)
    return {"text": text, "emotions": scores}


def emotion_detector(text: str) -> Dict[str, object]:
    """Detect emotions and return formatted results.

    Modified format (Task 3): returns a mapping with `text` and an
    `emotions` list where each item is a dict with `label` and `score`.

    For blank input, returns a dict with `status` 400 and `error` message
    (Task 7 requirement).
    """
    if text is None or not isinstance(text, str) or text.strip() == "":
        return {"status": 400, "error": "No text provided"}

    scores = _simple_emotion_scores(text)
    emotions_list: List[Dict[str, object]] = [
        {"label": k, "score": float(v)} for k, v in scores.items()
    ]
    return {"text": text, "emotions": emotions_list}


if __name__ == "__main__":
    # Quick manual test when run directly
    print(application("I am very happy today"))
