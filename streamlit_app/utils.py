import streamlit as st
import numpy as np
from face_sorter import load_known_faces

CSS_STYLES = """
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .stButton>button {
        width: 100%;
        background-color: #1f77b4;
        color: white;
        font-weight: bold;
    }
    </style>
"""

def apply_custom_styles():
    st.markdown(CSS_STYLES, unsafe_allow_html=True)

@st.cache_resource
def load_known_faces_cached(preset_folder):
    return load_known_faces(preset_folder)

def calculate_distances(embedding, known_embeddings):
    distances = {}
    for person_name, ref_embedding in known_embeddings.items():
        distance = np.linalg.norm(embedding - ref_embedding)
        distances[person_name] = distance
    return distances

