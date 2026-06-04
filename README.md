# Face Authentication API

## Objective
Implement a FastAPI service that accepts two face images and returns:

- Verification Result
- Similarity Score
- Bounding Boxes

## Technologies Used

- FastAPI
- OpenCV
- NumPy
- Uvicorn

## Run Commands

Install dependencies:

python -m pip install -r requirements.txt

Run application:

python -m uvicorn app:app --reload

Open Swagger UI:

http://127.0.0.1:8000/docs

## API Endpoint

POST /verify-face

## Sample Response

{
  "verification_result": "same person",
  "similarity_score": 80.0,
  "bounding_boxes_image1": [[100,50,150,150]],
  "bounding_boxes_image2": [[95,55,145,145]]
}
