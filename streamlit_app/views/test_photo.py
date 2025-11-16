import streamlit as st
import numpy as np
from PIL import Image
import os
import matplotlib.pyplot as plt
from face_detection import detect_face
from face_recognition import get_embedding
from config import THRESHOLD
from streamlit_app.utils import load_known_faces_cached, calculate_distances

def show_test_photo():
    st.markdown("## Test Face Recognition")
    st.markdown("Upload a photo to test face recognition against the known faces database.")
    
    app_database = "app_database"
    original_preset = "4CelebritiesPreset"
    
    preset_folder = app_database
    if not os.path.exists(app_database) or not any(os.path.isdir(os.path.join(app_database, f)) 
                                                    for f in os.listdir(app_database) if not f.startswith('.')):
        preset_folder = original_preset
        if os.path.exists(original_preset):
            st.info("Using original preset database. Add people in 'Manage Database' to create a custom database.")
    if not os.path.exists(preset_folder):
        st.error(f"Database folder '{preset_folder}' not found.")
        return
    
    if st.session_state.get('db_changed', False):
        load_known_faces_cached.clear()
        st.session_state.db_changed = False
    
    with st.spinner("Loading known faces..."):
        known_embeddings = load_known_faces_cached(preset_folder)
    
    if not known_embeddings:
        st.warning("No known faces found. Add people using the 'Manage Database' page.")
        return
    
    person_list = ', '.join(sorted(known_embeddings.keys()))
    st.success(f"Loaded {len(known_embeddings)} known person(s): {person_list}")
    
    st.markdown("---")
    
    uploaded_file = st.file_uploader(
        "Choose an image file",
        type=['jpg', 'jpeg', 'png'],
        help="Upload a photo containing a face to test recognition"
    )
    
    if uploaded_file is not None:
        image = Image.open(uploaded_file).convert("RGB")
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.image(image, caption="Uploaded Image", use_container_width=True)
        
        with col2:
            st.markdown("### Processing...")
            
            temp_path = f"temp_{uploaded_file.name}"
            image.save(temp_path)
            
            try:
                with st.spinner("Detecting face..."):
                    if not os.path.exists(temp_path):
                        image.save(temp_path)
                    face_tensor = detect_face(temp_path)
                
                if face_tensor is None:
                    st.error("No face detected in the image. Please upload an image with a clear, visible face.")
                    os.remove(temp_path)
                    return
                
                st.success("Face detected successfully")
                
                with st.spinner("Computing face embedding..."):
                    embedding = get_embedding(face_tensor)
                
                st.success("Embedding computed")
                
                with st.spinner("Comparing with known faces..."):
                    distances = calculate_distances(embedding, known_embeddings)
                
                best_match = min(distances, key=distances.get)
                best_distance = distances[best_match]
                
                st.markdown("---")
                st.markdown("### Recognition Results")
                
                if best_distance < THRESHOLD:
                    st.success(f"**Recognized as:** {best_match}")
                    st.metric("Distance Score", f"{best_distance:.4f}", 
                             delta=f"Below threshold ({THRESHOLD})", 
                             delta_color="normal")
                else:
                    st.warning(f"**Not recognized**")
                    st.metric("Distance Score", f"{best_distance:.4f}", 
                             delta=f"Above threshold ({THRESHOLD})", 
                             delta_color="inverse")
                    st.info(f"Closest match: {best_match} (distance too high)")
                
                st.markdown("---")
                st.markdown("### Distance Scores")
                
                sorted_distances = sorted(distances.items(), key=lambda x: x[1])
                
                fig, ax = plt.subplots(figsize=(10, 6))
                names = [name for name, _ in sorted_distances]
                dists = [dist for _, dist in sorted_distances]
                colors = ['#2ecc71' if d < THRESHOLD else '#e74c3c' for d in dists]
                
                bars = ax.barh(names, dists, color=colors, alpha=0.7)
                ax.axvline(x=THRESHOLD, color='orange', linestyle='--', linewidth=2, label=f'Threshold ({THRESHOLD})')
                ax.set_xlabel('Distance Score', fontsize=12)
                ax.set_ylabel('Person', fontsize=12)
                ax.set_title('Face Recognition Distance Scores', fontsize=14, fontweight='bold')
                ax.legend()
                ax.grid(axis='x', alpha=0.3)
                
                for i, (name, dist) in enumerate(sorted_distances):
                    ax.text(dist + 0.01, i, f'{dist:.4f}', 
                            va='center', fontsize=10)
                
                plt.tight_layout()
                st.pyplot(fig)
                
                st.markdown("#### Detailed Scores")
                distance_df = {
                    "Person": [name for name, _ in sorted_distances],
                    "Distance": [f"{dist:.4f}" for _, dist in sorted_distances],
                    "Status": ["Recognized" if dist < THRESHOLD else "Not Recognized" 
                              for _, dist in sorted_distances]
                }
                st.dataframe(distance_df, use_container_width=True, hide_index=True)
                
            except Exception as e:
                st.error(f"Error processing image: {str(e)}")
                st.exception(e)
            finally:
                if os.path.exists(temp_path):
                    os.remove(temp_path)
    
    else:
        st.info("Upload an image to test face recognition")

