"""Unit tests for emotion_detection package."""
import importlib


def test_package_import():
    mod = importlib.import_module("emotion_detection")
    assert hasattr(mod, "emotion_detector")


def test_emotion_detector_format():
    from emotion_detection import emotion_detector

    result = emotion_detector("I am happy and glad")
    assert "text" in result
    assert "emotions" in result
    emotions = result["emotions"]
    assert isinstance(emotions, list)
    # should contain at least one emotion with label 'joy'
    labels = [e["label"] for e in emotions]
    assert "joy" in labels


def test_blank_input_returns_400():
    from emotion_detection import emotion_detector

    result = emotion_detector("")
    assert isinstance(result, dict)
    assert result.get("status") == 400
    assert "error" in result
