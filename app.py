from flask import Flask, render_template, request, jsonify
import numpy as np
import joblib
import re

app = Flask(__name__)

# Load model
model = joblib.load("phishing_model.pkl")

def extract_features(url):
    features = []

    # 1. URL length
    features.append(len(url))

    # 2. HTTPS check
    features.append(1 if "https" in url else 0)

    # 3. @ symbol
    features.append(1 if "@" in url else 0)

    # 4. Dash in domain
    features.append(1 if "-" in url else 0)

    # 5. Dot count
    features.append(url.count("."))

    # 6. Digits count
    features.append(len(re.findall(r'\d', url)))

    # 7. Suspicious words
    suspicious = ["login", "verify", "bank", "secure", "account", "update",
                  "confirm", "signin", "password", "paypal", "ebay", "free"]
    features.append(1 if any(word in url.lower() for word in suspicious) else 0)

    # 8. Long URL (>75 chars)
    features.append(1 if len(url) > 75 else 0)

    return features


def get_feature_breakdown(url):
    """Return labelled feature values for UI display."""
    return {
        "URL Length": len(url),
        "Uses HTTPS": "Yes" if "https" in url else "No",
        "Has @ Symbol": "Yes" if "@" in url else "No",
        "Has Dash (-)": "Yes" if "-" in url else "No",
        "Dot Count": url.count("."),
        "Digit Count": len(re.findall(r'\d', url)),
        "Suspicious Words": "Yes" if any(w in url.lower() for w in
            ["login","verify","bank","secure","account","update",
             "confirm","signin","password","paypal","ebay","free"]) else "No",
        "Long URL (>75)": "Yes" if len(url) > 75 else "No",
    }


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    url = data.get("url", "").strip()

    if not url:
        return jsonify({"error": "Please enter a URL"}), 400

    # Add scheme if missing so analysis is consistent
    if not url.startswith("http"):
        url = "http://" + url

    features = extract_features(url)
    final = np.array(features).reshape(1, -1)

    prediction = model.predict(final)[0]
    proba = model.predict_proba(final)[0]

    confidence = round(float(max(proba)) * 100, 1)
    breakdown = get_feature_breakdown(url)

    return jsonify({
        "prediction": int(prediction),
        "label": "Phishing" if prediction == 1 else "Legitimate",
        "confidence": confidence,
        "breakdown": breakdown,
        "url": url,
    })


if __name__ == "__main__":
    app.run(debug=True)
