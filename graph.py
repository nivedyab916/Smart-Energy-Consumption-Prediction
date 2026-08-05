import matplotlib.pyplot as plt

actual = [40,65,100,120,150,180,220]
predicted = [42,70,95,118,148,182,225]

plt.figure(figsize=(8,5))
plt.plot(actual,label="Actual")
plt.plot(predicted,label="Predicted")
plt.xlabel("Samples")
plt.ylabel("Energy Consumption (Wh)")
plt.title("Actual vs Predicted Energy Consumption")
plt.legend()

plt.savefig("static/predictions.png")
plt.show()