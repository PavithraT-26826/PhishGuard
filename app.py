
from flask import Flask, render_template, request
from predict import generate_report
from database import create_database, save_scan, get_scans
from urllib.parse import urlparse

app = Flask(__name__)

create_database()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/scan", methods=["POST"])
def scan():

    url = request.form.get("url", "").strip()
    parsed = urlparse(url)

    if (
        parsed.scheme not in ["http", "https"]
        or not parsed.hostname
        or parsed.username
        or parsed.password
    ):
        return render_template(
            "result.html",
            url=url,
            result="Invalid URL",
            message="Please enter a valid HTTP or HTTPS URL.",
            features=None
        )

    report = generate_report(url)

    result = report["result"]
    features = report["features"]

    save_scan(url, result)

    return render_template(
        "result.html",
        url=url,
        result=result,
        message="Prediction generated using PhishGuard ML model.",
        features=features
    )


@app.route("/history")
def history():

    records = get_scans()

    return render_template(
        "history.html",
        records=records
    )


@app.route("/dashboard")
def dashboard():

    records = get_scans()

    total_scans = len(records)

    phishing_count = sum(
        1 for record in records
        if record[2] == "Potentially Phishing"
    )

    legitimate_count = sum(
        1 for record in records
        if record[2] == "Likely Legitimate"
    )

    return render_template(
        "dashboard.html",
        total_scans=total_scans,
        phishing_count=phishing_count,
        legitimate_count=legitimate_count
    )


if __name__ == "__main__":
    app.run(debug=True)
