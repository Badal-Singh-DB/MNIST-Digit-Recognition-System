
from flask import Flask, request, jsonify
import numpy as np
import tensorflow as tf
from preprocess import preprocess_image

app = Flask(__name__)
model = tf.keras.models.load_model("mnist_model.h5")

@app.route("/", methods=["GET"])
def home():
    return {"status": "MNIST Digit Recognition API Running"}

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.json
        image = np.array(data["image"], dtype=np.float32)
        image = preprocess_image(image)
        prediction = model.predict(image)
        digit = int(np.argmax(prediction))
        return jsonify({"predicted_digit": digit})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
