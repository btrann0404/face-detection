# test_face_detection.py
import sys
import numpy as np
from face_detection import detect_face
from face_recognition import get_embedding
from face_sorter import load_known_faces
from config import THRESHOLD
from PIL import Image

def recognize_face_by_name(image_path, preset_folder="4CelebritiesPreset"):
    """Test if a face can be detected and recognized by name."""
    print(f"Testing image: {image_path}")
    print(f"Using preset folder: {preset_folder}")
    print("-" * 50)
    
    # Step 1: Load known faces
    print("Loading known faces from preset folder...")
    known_embeddings = load_known_faces(preset_folder)
    
    if not known_embeddings:
        print(f"✗ No known faces found in '{preset_folder}'")
        print("  Make sure the preset folder contains subfolders with person names")
        return None
    
    print(f"✓ Loaded {len(known_embeddings)} known person(s): {list(known_embeddings.keys())}")
    print()
    
    # Step 2: Detect face in test image
    print("Detecting face in test image...")
    try:
        face_tensor = detect_face(image_path)
        
        if face_tensor is None:
            print("✗ No face detected in the image")
            return None
        
        print("✓ Face detected!")
        print()
        
    except Exception as e:
        print(f"✗ Error detecting face: {e}")
        return None
    
    # Step 3: Get embedding for the detected face
    print("Computing face embedding...")
    try:
        embedding = get_embedding(face_tensor)
        print("✓ Embedding computed")
        print()
    except Exception as e:
        print(f"✗ Error computing embedding: {e}")
        return None
    
    # Step 4: Compare with known faces
    print("Comparing with known faces...")
    best_match = None
    best_distance = float('inf')
    distances = {}
    
    for person_name, ref_embedding in known_embeddings.items():
        distance = np.linalg.norm(embedding - ref_embedding)
        distances[person_name] = distance
        if distance < best_distance:
            best_distance = distance
            best_match = person_name
    
    # Display all distances
    print("\nDistance scores (lower is better):")
    for person_name, dist in sorted(distances.items(), key=lambda x: x[1]):
        marker = " ← BEST" if person_name == best_match else ""
        print(f"  {person_name}: {dist:.4f}{marker}")
    print()
    
    # Step 5: Check if match is below threshold
    print(f"Threshold: {THRESHOLD}")
    print(f"Best match: {best_match}")
    print(f"Best distance: {best_distance:.4f}")
    print()
    
    if best_distance < THRESHOLD:
        print(f"✓ RECOGNIZED: {best_match}")
        print(f"  (Distance {best_distance:.4f} is below threshold {THRESHOLD})")
        return best_match
    else:
        print(f"✗ NOT RECOGNIZED")
        print(f"  (Distance {best_distance:.4f} is above threshold {THRESHOLD})")
        print(f"  Closest match was '{best_match}' but not close enough")
        return None

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python test_face_detection.py <image_path> [preset_folder]")
        print("Example: python test_face_detection.py 4CelebritiesPreset/ben/some_image.jpg")
        print("Example: python test_face_detection.py test_image.jpg 4CelebritiesPreset")
        sys.exit(1)
    
    image_path = sys.argv[1]
    preset_folder = sys.argv[2] if len(sys.argv) > 2 else "4CelebritiesPreset"
    
    result = recognize_face_by_name(image_path, preset_folder)
    
    if result:
        print(f"\n🎉 Success! The face was recognized as: {result}")
    else:
        print(f"\n❌ The face was not recognized or no face was detected.")