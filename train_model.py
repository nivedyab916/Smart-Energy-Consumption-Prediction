import pandas as pd
import pickle
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

# Load Dataset
df = pd.read_csv("dataset/energydata_complete.csv")

# Selected Features
features = [
    "T_out",
    "RH_out",
    "Windspeed",
    "Press_mm_hg",
    "T1",
    "RH_1",
    "Visibility",
    "Tdewpoint"
]

X = df[features]
y = df["Appliances"]

# Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train Model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Predictions
pred = model.predict(X_test)

# Evaluation Metrics
r2 = r2_score(y_test, pred)
mae = mean_absolute_error(y_test, pred)
rmse = mean_squared_error(y_test, pred) ** 0.5

print("=" * 50)
print("Model Performance")
print("=" * 50)

print(f"R² Score : {r2:.4f}")
print(f"MAE      : {mae:.2f}")
print(f"RMSE     : {rmse:.2f}")

# Save Model
pickle.dump(model, open("model.pkl", "wb"))

print("\nModel trained and saved successfully!")

# -------------------------------------------------
# GRAPH 1 : Actual vs Predicted (Line Chart)
# -------------------------------------------------

plt.figure(figsize=(10, 6))

plt.plot(
    y_test.values[:100],
    label="Actual",
    linewidth=2
)

plt.plot(
    pred[:100],
    label="Predicted",
    linestyle="--"
)

plt.title("Actual vs Predicted Energy Consumption")
plt.xlabel("Test Samples")
plt.ylabel("Energy Consumption (Wh)")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("static/line_graph.png")
plt.close()

# -------------------------------------------------
# GRAPH 2 : Scatter Plot
# -------------------------------------------------

plt.figure(figsize=(8, 8))

plt.scatter(
    y_test,
    pred,
    alpha=0.5
)

plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    linewidth=2
)

plt.title("Actual vs Predicted Energy Consumption")
plt.xlabel("Actual Energy Consumption (Wh)")
plt.ylabel("Predicted Energy Consumption (Wh)")
plt.grid(True)
plt.tight_layout()

plt.savefig("static/scatter_plot.png")
plt.close()

print("Graphs saved successfully!")
print("-> static/line_graph.png")
print("-> static/scatter_plot.png")