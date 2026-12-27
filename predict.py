
import joblib
import pandas as pd

from feature_extraction import extract_features

# Load URL model
saved_data = joblib.load("url_model.pkl")

model = saved_data["model"]
features = saved_data["features"]


def predict_url(url):

    # Extract features from submitted URL
    extracted = extract_features(url)

    # Arrange features in model training order
    input_data = pd.DataFrame(
        [[extracted[name] for name in features]],
        columns=features
    )

    # Predict
    prediction = model.predict(input_data)[0]

    if prediction == -1:
        return "Potentially Phishing"

    return "Likely Legitimate"

def generate_report(url):

    extracted = extract_features(url)
    result = predict_url(url)

    return {
        "url": url,
        "result": result,
        "features": extracted
    }
# Test
if __name__ == "__main__":

    url = "https://example.com"

    print("URL:", url)
    print("Prediction:", predict_url(url))
