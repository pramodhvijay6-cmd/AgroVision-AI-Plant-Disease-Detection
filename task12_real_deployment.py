from flask import Flask, render_template_string, request
import tensorflow as tf
import numpy as np
from PIL import Image

app = Flask(__name__)

# Load trained model
model = tf.keras.models.load_model("agrovision_model.h5")

# Class names
class_names = [
    "Tomato Early Blight",
    "Tomato Late Blight",
    "Tomato Healthy"
]

html = """
<!DOCTYPE html>
<html>
<head>
    <title>AgroVision AI</title>
</head>
<body>

<h1>AgroVision AI - Real Disease Prediction</h1>

<form method="POST" enctype="multipart/form-data">

    <input type="file" name="file">

    <input type="submit" value="Predict">

</form>

{% if prediction %}

<h2>Prediction Result</h2>

<p><b>Disease:</b> {{ prediction }}</p>

<p><b>Confidence:</b> {{ confidence }}%</p>
<p><b>AI Recommendation:</b> {{ advice }}</p>

{% endif %}

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None
    confidence = None

    if request.method == "POST":

        file = request.files["file"]

        image = Image.open(file).resize((64,64))

        image_array = np.array(image)

        image_array = image_array / 255.0

        image_array = np.expand_dims(image_array, axis=0)

        predictions = model.predict(image_array)

        predicted_class = np.argmax(predictions)

        confidence = round(
            100 * np.max(predictions),
            2
        )

        prediction = class_names[predicted_class]
        recommendations = {

          "Tomato Early Blight":
          "Use copper-based fungicides and remove infected leaves.",

          "Tomato Late Blight":
          "Avoid excess moisture and apply protective fungicide spray.",

          "Tomato Healthy":
          "Plant is healthy. Maintain proper irrigation and monitoring."
        }

        advice = recommendations[prediction]

    return render_template_string(
    html,
    prediction=prediction,
    confidence=confidence,
    advice=advice if prediction else None
)
 
if __name__ == "__main__":

    print("\n[INFO] Starting AgroVision AI Server...\n")

    app.run(debug=True)