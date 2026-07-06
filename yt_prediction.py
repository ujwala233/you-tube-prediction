import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Load Dataset
df = pd.read_csv("youtube_earnings.csv")

print("Dataset Loaded Successfully")
print(df.head())

# Features (Inputs)
X = df[
    [
        "Subscribers",
        "Total_Views",
        "Videos_Uploaded",
        "Avg_Views_Per_Video"
    ]
]

# Target (Output)
y = df["Monthly_Earnings"]

# Handle missing values by dropping rows with NaNs
# This ensures the model receives clean data.
initial_rows = df.shape[0]
combined = pd.concat([X, y], axis=1)
combined_cleaned = combined.dropna()
if combined_cleaned.shape[0] < initial_rows:
    print(f"\nWarning: Dropped {initial_rows - combined_cleaned.shape[0]} rows due to missing values.")
X = combined_cleaned[X.columns]
y = combined_cleaned[y.name]

# Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train Model
model = LinearRegression()

model.fit(X_train, y_train)

print("\nModel Trained Successfully")

# Take User Inputs
print("\nEnter Channel Details")

subscribers = int(input("Subscribers: "))
total_views = int(input("Total Views: "))
videos_uploaded = int(input("Videos Uploaded: "))
avg_views = int(input("Average Views Per Video: "))

# Create a DataFrame for prediction to retain feature names
new_channel_data = pd.DataFrame([[subscribers, total_views, videos_uploaded, avg_views]],
                                 columns=X.columns) # Use column names from X

# Predict
prediction = model.predict(
    [[
        subscribers,
        total_views,
        videos_uploaded,
        avg_views
    ]]
)

print("\n================================")
print(f"Predicted Monthly Earnings: ${prediction[0]:,.2f}")
print("================================")