# 🛡️ Phishing Website Detector

An ML-powered web app that detects phishing URLs using a **RandomForest** classifier.

## 📁 Project Structure

```
phishing_detector/
├── app.py               # Flask backend + feature extraction
├── train_model.py       # Model training script
├── phishing_model.pkl   # Trained model (already included)
├── requirements.txt     # Python dependencies
├── Procfile             # Render/Heroku start command
├── render.yaml          # Render deploy config
└── templates/
    └── index.html       # Frontend UI
```

## 🚀 Deploy on Render (Free)

### Step 1 — Push to GitHub
```bash
cd phishing_detector
git init
git add .
git commit -m "Initial commit: Phishing Detector"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/phishing-detector.git
git push -u origin main
```

### Step 2 — Deploy on Render
1. Go to [https://render.com](https://render.com) and sign up / log in
2. Click **New → Web Service**
3. Connect your **GitHub** account and select the repo
4. Render will auto-detect settings from `render.yaml`
5. Set these manually if needed:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Environment:** Python 3
6. Click **Deploy** — your app goes live in ~2 minutes!

## 🧪 Run Locally

```bash
pip install -r requirements.txt
python app.py
# Visit http://127.0.0.1:5000
```

## 🔬 Features Analyzed

| Feature        | Description                        |
|----------------|------------------------------------|
| URL Length     | Total length of the URL            |
| HTTPS          | Whether URL uses HTTPS             |
| @ Symbol       | Presence of @ (common in phishing) |
| Dash (-)       | Hyphen in URL domain               |
| Dot Count      | Number of dots in URL              |
| Digit Count    | Number of digits in URL            |
| Suspicious Words | login, verify, bank, secure, etc. |
| Long URL       | URL longer than 75 characters      |

## 🔁 Retrain Model

```bash
python train_model.py
```
"# phishing-website-detection" 
