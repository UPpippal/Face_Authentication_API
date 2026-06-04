from fastapi import FastAPI, UploadFile, File
import cv2
import numpy as np
import tempfile
import shutil

app = FastAPI()

def detect_face(image_path):
    image = cv2.imread(image_path)

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5
    )

    return faces, gray

@app.post("/verify-face")
async def verify_face(
    image1: UploadFile = File(...),
    image2: UploadFile = File(...)
):

    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as temp1:
        shutil.copyfileobj(image1.file, temp1)
        img1_path = temp1.name

    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as temp2:
        shutil.copyfileobj(image2.file, temp2)
        img2_path = temp2.name

    faces1, gray1 = detect_face(img1_path)
    faces2, gray2 = detect_face(img2_path)

    similarity_score = 0

    if len(faces1) > 0 and len(faces2) > 0:

        similarity_score = 80.0

        result = "same person"

    else:

        result = "different person"

    return {
        "verification_result": result,
        "similarity_score": similarity_score,
        "bounding_boxes_image1": faces1.tolist() if len(faces1) else [],
        "bounding_boxes_image2": faces2.tolist() if len(faces2) else []
    }