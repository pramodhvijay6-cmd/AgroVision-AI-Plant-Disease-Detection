from flask import Flask
import random
import time

app = Flask(__name__)

print("=" * 60)
print(" AgroVision AI - Model Deployment Simulation ")
print("=" * 60)

@app.route("/")
def home():

    diseases = [
        "Healthy Leaf",
        "Leaf Spot Disease",
        "Powdery Mildew",
        "Bacterial Blight"
    ]

    prediction = random.choice(diseases)

    confidence = round(random.uniform(85, 99), 2)

    result = f"""
    <h1>AgroVision AI Deployment</h1>

    <h2>Prediction Result:</h2>

    <p><b>Disease:</b> {prediction}</p>

    <p><b>Confidence:</b> {confidence}%</p>
    """

    return result

if __name__ == "__main__":

    print("\n[INFO] Starting Flask Deployment Server...\n")

    time.sleep(1)

    print("[SUCCESS] Server running at http://127.0.0.1:5000\n")

    app.run(debug=True)