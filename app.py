import joblib

model = joblib.load("model.joblib")

print("===== Salary Prediction =====")

experience = float(input("Enter Years of Experience: "))

prediction = model.predict([[experience]])

print(f"\nPredicted Salary: ₹{prediction[0]:.2f}")