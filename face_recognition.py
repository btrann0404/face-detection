# face_recognition.py
import torch
import numpy as np
from facenet_pytorch import InceptionResnetV1

def get_embedding(face):
    resnet = InceptionResnetV1(pretrained="casia-webface").eval()
    face = face.unsqueeze(0)  # Add batch dimension
    with torch.no_grad():
        embedding = resnet(face).numpy().flatten()
    return embedding
