# YOLO Indoor Object Detection

## Overview
This project demonstrates training and using a **YOLOv11 object detection model** for indoor object detection using the Kaggle dataset **[thepbordin/indoor-object-detection](https://www.kaggle.com/datasets/thepbordin/indoor-object-detection)**.

The notebook automates:
1. Downloading and preparing the dataset.
2. Fixing the `data.yaml` paths.
3. Training YOLOv11 on the dataset.
4. Downloading the best-trained model (`best.pt`).

---

## Dataset
- **Source:** Kaggle dataset `thepbordin/indoor-object-detection`.
- **Structure:**
indoor-object-detection/
├── train/images
├── valid/images
├── test/images
└── data.yaml

yaml
Copy code
- The notebook modifies `data.yaml` to ensure proper paths for training, validation, and testing.

---

## Requirements
- Python 3.10+
- Ultralytics YOLOv11
- OpenCV (for inference/visualization)
- KaggleHub (for downloading Kaggle datasets)
- Google Colab (optional, for cloud training)

Install dependencies:

```bash
pip install ultralytics opencv-python kagglehub
Training the Model
The notebook downloads the dataset using kagglehub.

Copies the dataset to /content/indoor-object-detection.

Fixes the data.yaml paths for train, val, and test sets.

Trains YOLOv11 small model (yolo11s.pt) for 20 epochs with batch size 16 and image size 640.

The best model weights are saved under:

swift
Copy code
/content/runs/detect/train5/weights/best.pt
Example training code:

python
Copy code
from ultralytics import YOLO

model = YOLO('yolo11s.pt')
model.train(
    data='/content/data_fixed.yaml',
    epochs=20,
    imgsz=640,
    batch=16
)
Downloading the Trained Model
After training, download the best weights:

python
Copy code
from google.colab import files
files.download("/content/runs/detect/train5/weights/best.pt")
Inference Example
Run inference on images or webcam feed using the trained model:

python
Copy code
import cv2
from ultralytics import YOLO

model = YOLO("best.pt")  # Load trained model
cap = cv2.VideoCapture(0)  # Webcam

while True:
    ret, frame = cap.read()
    if not ret:
        break
    results = model.predict(frame, conf=0.5)
    annotated_frame = results[0].plot()
    cv2.imshow("YOLOv11 Detection", annotated_frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
Notes
For larger datasets or more complex models (n/s/m/l/x), adjust the YOLO model variant and batch size according to your hardware.

The notebook is designed to run on Google Colab, but can be adapted to local Python environments.

Training parameters (epochs, image size, batch size) can be customized.

References
Ultralytics YOLO

Kaggle Indoor Object Detection Dataset

yaml
Copy code

---

If you want, I can also **create a README specifically for your Tennis Detection project** that includes:

- Both YOLO models (ball + players)  
- Streamlit deployment instructions  
- Video upload & download  

This would make your GitHub repo ready to share.  

Do you want me to create that one too?