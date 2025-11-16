import os
import shutil
import numpy as np
from config import THRESHOLD, get_output_folder
from face_recognition import get_embedding
from face_detection import detect_face
from PIL import Image
import matplotlib.pyplot as plt

def load_known_faces(preset_folder: str):
    """
    Load embeddings from each subfolder in 'preset_folder'.
    Return a dict {folder_name: average_embedding}.
    """
    known_embeddings = {}
    if not os.path.exists(preset_folder):
        return known_embeddings

    for person_name in os.listdir(preset_folder):
        person_folder = os.path.join(preset_folder, person_name)
        if not os.path.isdir(person_folder):
            continue

        embeddings = []
        for img_name in os.listdir(person_folder):
            if img_name.startswith('.'):
                continue
            img_path = os.path.join(person_folder, img_name)
            face_tensor = detect_face(img_path)
            if face_tensor is not None:
                embedding = get_embedding(face_tensor)
                embeddings.append(embedding)

        if embeddings:
            # Average all embeddings in this folder to get a representative embedding
            known_embeddings[person_name] = np.mean(embeddings, axis=0)

    return known_embeddings

def define_faces(define_folder="define_faces", preset_folder="preset_faces", show_plot=False):
    """
    1. Load known embeddings from preset_folder.
    2. For each image in define_folder:
       - Detect a face and compute its embedding.
       - Compare with known embeddings to find the best match.
       - If the distance is below THRESHOLD, move the image to the corresponding folder.
         (Override any duplicate.)
       - Otherwise, group unknown images by similarity.
    3. For each unknown group:
       - Display the first image and prompt for the new person's name.
       - Move all images in the group to the corresponding folder (overriding duplicates).
       - Update known embeddings with the representative embedding of the group.
    4. After processing, define_folder should be empty.
    5. Create an output folder with only the images processed from define_faces (sorted).
    """
    os.makedirs(preset_folder, exist_ok=True)

    # 1. Load known embeddings from preset_folder
    known_embeddings = load_known_faces(preset_folder)

    # Dictionary to track images processed from define_faces only.
    processed_images_by_person = {}

    # List to hold unknown groups.
    # Each group is a dict with keys:
    # "representative": average embedding,
    # "images": list of tuples (img_path, embedding)
    unknown_groups = []
    all_distances = []

    def add_to_unknown_group(img_path, embedding):
        """
        Add an unknown image to an existing group if similar,
        otherwise create a new group.
        """
        for group in unknown_groups:
            if np.linalg.norm(embedding - group["representative"]) < THRESHOLD:
                group["images"].append((img_path, embedding))
                group["representative"] = np.mean([emb for _, emb in group["images"]], axis=0)
                return
        unknown_groups.append({
            "representative": embedding,
            "images": [(img_path, embedding)]
        })

    # 2. Process each file in define_folder in sorted order
    for img_name in sorted(os.listdir(define_folder)):
        # Skip hidden/system files
        if img_name.startswith('.'):
            continue

        img_path = os.path.join(define_folder, img_name)
        if not os.path.isfile(img_path):
            continue

        face_tensor = detect_face(img_path)
        if face_tensor is None:
            print(f"No face detected in '{img_name}'. Removing it.")
            os.remove(img_path)
            continue

        # Compute embedding
        embedding = get_embedding(face_tensor)

        # Find the best match among known embeddings
        best_match = None
        best_distance = float('inf')
        for person_name, ref_embedding in known_embeddings.items():
            distance = np.linalg.norm(embedding - ref_embedding)
            all_distances.append(distance)
            if distance < best_distance:
                best_distance = distance
                best_match = person_name

        # If a match is found, move the file immediately; otherwise, add to an unknown group
        if best_distance < THRESHOLD and best_match is not None:
            recognized_name = best_match
            print(f"Image '{img_name}' recognized as '{recognized_name}' (distance: {best_distance:.4f}).")
            dest_folder = os.path.join(preset_folder, recognized_name)
            os.makedirs(dest_folder, exist_ok=True)
            dest_path = os.path.join(dest_folder, img_name)
            # Always override duplicates:
            if os.path.exists(dest_path):
                print(f"File '{img_name}' already exists in '{recognized_name}'. Overriding it.")
                os.remove(dest_path)
            shutil.move(img_path, dest_path)
            processed_images_by_person.setdefault(recognized_name, []).append(img_name)
        else:
            add_to_unknown_group(img_path, embedding)

    # 3. Process each unknown group
    for group in unknown_groups:
        if not group["images"]:
            continue

        first_img_path, _ = group["images"][0]
        try:
            img_to_show = Image.open(first_img_path)
            img_to_show.show()
        except Exception as e:
            print(f"Error opening image '{first_img_path}': {e}")
        # new_person_folder = input("Type the new person's name for this group (or press enter to use 'Unknown'): ")
        new_person_folder = False
        if not new_person_folder:
            new_person_folder = "Unknown"
        recognized_name = new_person_folder

        print(f"Assigning group starting with '{os.path.basename(first_img_path)}' to '{recognized_name}'.")
        dest_folder = os.path.join(preset_folder, recognized_name)
        os.makedirs(dest_folder, exist_ok=True)

        for img_path, _ in group["images"]:
            img_name = os.path.basename(img_path)
            dest_path = os.path.join(dest_folder, img_name)
            # Always override duplicates:
            if os.path.exists(dest_path):
                print(f"File '{img_name}' already exists in '{recognized_name}'. Overriding it.")
                os.remove(dest_path)
            shutil.move(img_path, dest_path)
            processed_images_by_person.setdefault(recognized_name, []).append(img_name)
            print(f"Image '{img_name}' assigned to '{recognized_name}'.")

        # Update known_embeddings with the representative embedding if this is a new person
        if recognized_name not in known_embeddings:
            known_embeddings[recognized_name] = group["representative"]

    print("All images in define_faces have been processed. The folder should now be empty.")

    # 4. Create the output folder that contains only images processed from define_faces.
    output_folder = get_output_folder(define_folder)
    if os.path.exists(output_folder):
        shutil.rmtree(output_folder)
    os.makedirs(output_folder, exist_ok=True)


    # Iterate only over the processed images from this run.
    for person_name in sorted(processed_images_by_person.keys()):
        output_person_dir = os.path.join(output_folder, person_name)
        os.makedirs(output_person_dir, exist_ok=True)
        for img_name in sorted(processed_images_by_person[person_name]):
            src_img = os.path.join(preset_folder, person_name, img_name)
            dst_img = os.path.join(output_person_dir, img_name)
            shutil.copy(src_img, dst_img)
            print(f"Copied {src_img} to {dst_img}")

    print(f"Output folder '{output_folder}' has been created with sorted images from this define_faces run.")

    #step 5: for plotting

    if all_distances and show_plot:
            plot_embedding_distances(all_distances)

    # return len(identity_dict), num_images  # Return number of clusters and processed images

def plot_embedding_distances(all_distances):
    """Plot histogram of embedding distances."""
    plt.figure(figsize=(8, 5))
    plt.hist(all_distances, bins=50, color='b', alpha=0.7)
    plt.xlabel("Embedding Distance")
    plt.ylabel("Frequency")
    plt.title("Distribution of Embedding Distances")
    plt.grid(True)
    plt.show()
# Uncomment the lines below for testing directly:
# if __name__ == "__main__":
#     define_faces("define_faces", "preset_faces")
