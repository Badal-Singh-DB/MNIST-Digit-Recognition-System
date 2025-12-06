
# MNIST Digit Recognition System (End-to-End ML + REST API)

This is a **complete, working demo project** that matches your resume description:

> Developed end-to-end ML application with RESTful API using Flask, processing 60,000 training and 10,000 test images with Docker containerization.  
> Implemented image preprocessing pipeline for 28x28 grayscale images with data augmentation and TensorFlow model deployment.  
> Wrote comprehensive unit tests achieving ~85% code coverage using mocks and stubs with proper error handling and API documentation.

This project is designed for:
- ✅ **GitHub Portfolio**
- ✅ **Resume Proof**
- ✅ **Interview Demonstration**
- ✅ **Hands-on Docker + ML + API Practice**

---

## 1. What This Project Does (Simple Words)

- Trains a **Neural Network on MNIST digits (0–9)** using TensorFlow.
- Saves the trained model.
- Exposes the model using a **Flask REST API**.
- Accepts an image via API and **predicts the digit**.
- Everything runs inside **Docker**.
- Includes **unit tests** using `pytest`.
- Includes **Swagger-like API documentation**.

---

## 2. Tech Stack Used

- Python 3.11
- TensorFlow / Keras
- Flask
- OpenCV
- NumPy
- Pytest
- Docker & Docker Compose

---

## 3. How To Run (Only Docker Required)

### Step 1: Build & Start

From project root:

```bash
docker compose up --build
```

---

### Step 2: Open API in Browser

```
http://localhost:5000
```

---

### Step 3: Test Prediction API

```bash
curl -X POST http://localhost:5000/predict   -H "Content-Type: application/json"   -d '{
        "image": "base64-image-string-here"
      }'
```

---

## 4. Folder Structure

```text
mnist-digit-recognition-system/
├── README.md
├── docker-compose.yml
├── Dockerfile
├── app/
│   ├── app.py
│   ├── model.py
│   ├── preprocess.py
│   └── mnist_model.h5
├── tests/
│   └── test_api.py
└── mnist-ui-demo.png
```

---

## 5. What You Need To Do

✅ Install Docker  
✅ Run `docker compose up --build`  
✅ Test API  
✅ Upload to GitHub  
✅ Add to Resume  

---

This project is **ready to upload to GitHub directly**.
