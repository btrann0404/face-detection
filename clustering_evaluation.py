import os
import sys
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from collections import defaultdict
from config import THRESHOLD
from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score, precision_recall_fscore_support, confusion_matrix

def evaluate_clustering(true_labels_folder, predicted_labels_folder, output_folder=None):
    # Set default output folder for misclassified images if not provided
    if output_folder is None:
        output_folder = "evaluation_results"

    misclassified_images_folder = os.path.join(output_folder, "misclassified_images")
    os.makedirs(misclassified_images_folder, exist_ok=True)
    os.makedirs(output_folder, exist_ok=True)

    print(f"Evaluating clustering:")
    print(f"  - Ground truth: {true_labels_folder}")
    print(f"  - Predictions: {predicted_labels_folder}")
    print(f"  - Output folder: {output_folder}")

    # Function to assign numeric labels to people
    def get_label_mapping(folder_path):
        label_mapping = {}
        person_folders = sorted([f for f in os.listdir(folder_path)
                               if os.path.isdir(os.path.join(folder_path, f))
                               and not f.startswith('.')])
        if "Unknown" in person_folders:
            person_folders.remove("Unknown")
            person_folders.append("Unknown")
        print(person_folders)
        # person_folders.append("Unknown")

        # Map folder names to consistent numeric labels
        folder_to_id = {name: idx for idx, name in enumerate(person_folders)}

        print(f"\nLabel Mapping for {folder_path}: {folder_to_id}")  # Debug print

        for person_folder in person_folders:
            if person_folder != os.path.join(folder_path, "Unknown"):
                person_path = os.path.join(folder_path, person_folder)
                for img_name in os.listdir(person_path):
                    if not img_name.startswith('.'):
                        label_mapping[img_name] = folder_to_id[person_folder]  # Assign consistent ID

        return label_mapping

    # Get ground truth and predicted labels
    true_labels = get_label_mapping(true_labels_folder)
    predicted_labels = get_label_mapping(predicted_labels_folder)

    print(true_labels, predicted_labels)

    # Find images that exist in both folders
    common_images = list(set(true_labels.keys()) & set(predicted_labels.keys()))

    if not common_images:
        print("Error: No common images found between the true and predicted folders!")
        return

    print(f"Found {len(common_images)} common images for evaluation.")

    # Create label arrays
    y_true = np.array([true_labels[img] for img in common_images])
    y_pred = np.array([predicted_labels[img] for img in common_images])

    # Compute clustering evaluation metrics
    ari_score = adjusted_rand_score(y_true, y_pred)
    nmi_score = normalized_mutual_info_score(y_true, y_pred)
    precision, recall, f1_score, _ = precision_recall_fscore_support(y_true, y_pred, average="weighted", zero_division=1)

    # Compute Confusion Matrix
    conf_matrix = confusion_matrix(y_true, y_pred)
    plt.figure(figsize=(10, 8))
    sns.heatmap(conf_matrix, annot=True, fmt='d', cmap='Blues',
                xticklabels=np.unique(y_true), yticklabels=np.unique(y_pred))
    plt.xlabel("True Label")
    plt.ylabel("Predicted Label")
    plt.title("Confusion Matrix for Face Clustering")
    plt.tight_layout()

    # Save the confusion matrix
    matrix_path = os.path.join(output_folder, "confusion_matrix.png")
    plt.savefig(matrix_path)
    print(f"Confusion matrix saved to {matrix_path}")
    plt.close()

    # Compute Pairwise Errors
    def compute_pairwise_errors(y_true, y_pred):
        incorrect_pairs, total_pairs = 0, 0
        same_person_true = defaultdict(set)
        same_person_pred = defaultdict(set)
        # Group images by their labels
        for img, label in zip(common_images, y_true):
            same_person_true[label].add(img)
        for img, label in zip(common_images, y_pred):
            same_person_pred[label].add(img)
        # Count incorrect and total pairs
        for true_group in same_person_true.values():
            true_group = list(true_group)  # Convert set to list
            for i in range(len(true_group)):
                for j in range(i + 1, len(true_group)):  # Avoid self-comparison
                    img1, img2 = true_group[i], true_group[j]
                    total_pairs += 1
                    if img2 not in same_person_pred[y_pred[common_images.index(img1)]]:
                        incorrect_pairs += 1  # Misclassified pair
        return incorrect_pairs, total_pairs

    incorrect_pairs, total_pairs = compute_pairwise_errors(y_true, y_pred)
    pairwise_error_rate = incorrect_pairs / total_pairs if total_pairs > 0 else 0

    # Display Results
    results = {
        "Adjusted Rand Index (ARI)": f"{ari_score:.4f}",
        "Normalized Mutual Information (NMI)": f"{nmi_score:.4f}",
        "Precision": f"{precision:.4f}",
        "Recall": f"{recall:.4f}",
        "F1 Score": f"{f1_score:.4f}",
        "Pairwise Error Rate": f"{pairwise_error_rate:.4f} ({incorrect_pairs}/{total_pairs} incorrect pairs)"
    }

    # Print results to console
    print("\nEvaluation Results:")
    for metric, value in results.items():
        print(f"{metric}: {value}")

    # Save results to file
    with open(os.path.join(output_folder, "evaluation_results.txt"), "w") as f:
        f.write("Clustering Evaluation Results\n")
        f.write(f"Threshold Value Used: {THRESHOLD}\n")
        f.write(f"True Labels: {true_labels_folder}\n")
        f.write(f"Predicted Labels: {predicted_labels_folder}\n\n")
        for metric, value in results.items():
            f.write(f"{metric}: {value}\n")

    return results

def main():
    # Set default folders
    default_true_folder = "test_faces_celebrities"
    default_pred_folder = "sorted_faces_celebrities"

    # Parse command line arguments
    if len(sys.argv) >= 3:
        true_folder = sys.argv[1]
        pred_folder = sys.argv[2]
        output_folder = sys.argv[3] if len(sys.argv) > 3 else "evaluation_results"
    else:
        print("Usage: python clustering_evaluation.py [true_labels_folder] [predicted_labels_folder] [output_folder]")
        print(f"Using default values: {default_true_folder} {default_pred_folder}")
        true_folder = default_true_folder
        pred_folder = default_pred_folder
        output_folder = "evaluation_results"

    # Check if folders exist
    if not os.path.exists(true_folder):
        print(f"Error: True labels folder '{true_folder}' not found!")
        return

    if not os.path.exists(pred_folder):
        print(f"Error: Predicted labels folder '{pred_folder}' not found!")
        return

    # Run evaluation
    evaluate_clustering(true_folder, pred_folder, output_folder)

if __name__ == "__main__":
    main()
