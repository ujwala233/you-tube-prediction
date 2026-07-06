# YouTube Earnings Predictor

A simple machine learning project that predicts a YouTube channel's **monthly earnings** based on channel statistics using **Linear Regression**.

## 📌 Overview

This project uses `scikit-learn`'s Linear Regression model to predict monthly earnings from four key channel metrics:

- Subscribers
- Total Views
- Videos Uploaded
- Average Views Per Video

The model is trained on a dataset (`youtube_earnings.csv`) and then used to predict earnings for a new channel based on user input.

## 🛠️ Tech Stack

- Python 3
- pandas
- scikit-learn

## 📂 Project Structure

```
├── youtube_earnings.py     # Main script
├── youtube_earnings.csv    # Dataset (required, not included)
└── README.md
```

## 📊 Dataset

The script expects a CSV file named `youtube_earnings.csv` in the same directory, with at least the following columns:

| Column | Description |
|---|---|
| `Subscribers` | Number of channel subscribers |
| `Total_Views` | Total views across all videos |
| `Videos_Uploaded` | Number of videos uploaded |
| `Avg_Views_Per_Video` | Average views per video |
| `Monthly_Earnings` | Target variable — monthly earnings |

> Rows with missing values are automatically dropped before training.

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/youtube-earnings-predictor.git
cd youtube-earnings-predictor
```

### 2. Install dependencies

```bash
pip install pandas scikit-learn
```

### 3. Add your dataset

Place your `youtube_earnings.csv` file in the project root.

### 4. Run the script

```bash
python youtube_earnings.py
```

### 5. Enter channel details when prompted

```
Enter Channel Details
Subscribers: 100000
Total Views: 5000000
Videos Uploaded: 120
Average Views Per Video: 40000
```

### Output

```
================================
Predicted Monthly Earnings: $XXXX.XX
================================
```

## ⚙️ How It Works

1. **Load Data** — Reads the dataset using pandas.
2. **Select Features & Target** — Uses `Subscribers`, `Total_Views`, `Videos_Uploaded`, and `Avg_Views_Per_Video` as inputs, and `Monthly_Earnings` as the target.
3. **Clean Data** — Drops rows with missing values.
4. **Train/Test Split** — Splits data 80/20 for training and testing.
5. **Train Model** — Fits a `LinearRegression` model on the training data.
6. **Predict** — Takes user input for a new channel and predicts its monthly earnings.

## 📈 Future Improvements

- Add model evaluation metrics (R², MAE, RMSE)
- Try other regression models (Random Forest, XGBoost)
- Add a web interface (Flask/Streamlit)
- Visualize feature importance and predictions

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
