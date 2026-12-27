# PhishGuard – ML-Based Phishing URL Detection

PhishGuard is a machine-learning-based web application that analyzes submitted URLs and predicts whether they are potentially phishing or likely legitimate.

## Features

- URL validation
- Machine learning-based URL classification
- Seven URL security feature analysis
- Detailed scan result report
- Scan history using SQLite database
- Security dashboard with scan statistics and chart

## Technologies Used

- **Frontend:** HTML, CSS
- **Backend:** Python, Flask
- **Machine Learning:** Scikit-learn, Random Forest
- **Database:** SQLite
- **Data Processing:** Pandas, NumPy
- **Visualization:** Chart.js

## Project Structure

```text
PhishGuard/
│
├── app.py
├── feature_extraction.py
├── predict.py
├── train_model.py
├── database.py
├── phishing.csv
├── url_model.pkl
│
├── templates/
│   ├── index.html
│   ├── result.html
│   ├── history.html
│   └── dashboard.html
│
├── static/
│   └── style.css
│
└── README.md
```

## How It Works

1. The user submits a URL.
2. PhishGuard validates the URL.
3. Seven security-related features are extracted.
4. The trained Random Forest model predicts the URL category.
5. The application displays the prediction and feature analysis.
6. Scan details are stored in an SQLite database.
7. Users can view scan history and dashboard statistics.

## Running the Project

1. Clone the repository.
2. Install the required packages:

```bash
pip install flask pandas scikit-learn scipy numpy joblib
```

3. Run the application:

```bash
python app.py
```

4. Open `http://127.0.0.1:5000` in your browser.

## Important Note

PhishGuard is an educational cybersecurity project. Its predictions are experimental and do not guarantee that a website is safe or malicious.

## Author

**Pavithra T.**

B.E. Computer Science and Engineering

