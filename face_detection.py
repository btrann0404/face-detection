# face_detection.py
import torch
from facenet_pytorch import MTCNN
from PIL import Image

def detect_face(image_path):
    mtcnn = MTCNN(keep_all=False)  # Detect a single face
    img = Image.open(image_path).convert("RGB")
    aligned_face = mtcnn(img)
    return aligned_face
