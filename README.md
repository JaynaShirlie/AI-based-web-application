# Emotion Detection (Watson NLP mock)

This repository contains a small emotion detection package used for coursework.

Files:
- `emotion_detection/__init__.py` — package initializer
- `emotion_detection/emotion_detection.py` — main application and `emotion_detector` function
- `server.py` — Flask server exposing `/detect` and `run_static_analysis()` helper
- `tests/test_emotion_detection.py` — pytest unit tests
- `conftest.py` — ensures local package is importable during tests
- `requirements.txt` — Python dependencies

Quick start

1. Create a virtual environment (recommended) and install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

2. Run unit tests:

```powershell
pytest -q
```

3. Run the Flask server for manual testing:

```powershell
set FLASK_APP=server.py
flask run
# then POST to the endpoint:
curl -X POST -H "Content-Type: application/json" -d "{\"text\":\"I am happy\"}" http://127.0.0.1:5000/detect
```

4. Run static analysis (pylint):

```powershell
python -c "from server import run_static_analysis; rc, out = run_static_analysis(); print(out)"
```

Publishing to GitHub

1. Initialize git and push (run locally):

```powershell
git init
git add .
git commit -m "Initial emotion detection package"
git remote add origin https://github.com/<your-username>/<repo>.git
git branch -M main
git push -u origin main
```

Screenshots

- To capture the deployment screenshot, open the server URL in a browser and take a screenshot named `6b_deployment_test.png`.
- To capture error handling, POST an empty `text` payload and take `7c_error_handling_interface.png`.
