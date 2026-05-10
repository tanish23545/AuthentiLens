# AuthentiLens

AuthentiLens is an image forensics project for detecting manipulated images and visualizing suspected tampered regions. It combines classification models, segmentation models, and a Noiseprint-inspired residual analysis workflow.

## Model Checkpoints

Large model checkpoints are hosted on Hugging Face instead of GitHub:

https://huggingface.co/KajuPeanuts/authentilens-checkpoints

The app expects checkpoints locally in:

```text
Archive 2/
```

This folder is ignored by Git so large `.pth` files are not pushed to GitHub.

## Download Checkpoints

Install the Hugging Face Hub package:

```powershell
pip install -U "huggingface_hub[cli]"
```

Login if the repo is private:

```powershell
hf auth login
```

Download the checkpoints into `Archive 2`:

```powershell
python download_checkpoints.py
```

## Run Without Docker

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r backend\requirements.txt
pip install -r frontend\requirements.txt
```

Start the backend in one terminal:

```powershell
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000
```

Start the frontend in another terminal:

```powershell
cd frontend
streamlit run app.py
```

Open:

```text
http://localhost:8501
```

## Run Enhanced Streamlit Demo

The root `app.py` loads all model families from `Archive 2`:

```powershell
streamlit run app.py
```

## Tech Stack

Python, PyTorch, Torchvision, Segmentation Models PyTorch, OpenCV, NumPy, Pillow, FastAPI, Streamlit, Hugging Face Hub.
