# Showcase Materials

This folder contains example outputs and evaluation results to demonstrate the face detection and recognition system.

## Contents

### `evaluation_results/`
- **confusion_matrix.png**: Confusion matrix showing classification accuracy
- **evaluation_results.txt**: Detailed metrics including:
  - Adjusted Rand Index (ARI): 0.7376
  - Normalized Mutual Information (NMI): 0.8776
  - Precision: 0.9184
  - Recall: 0.8857
  - F1 Score: 0.8724
- **misclassified_images/**: Examples of incorrectly classified faces

### `sample_output/`
- **sorted_4CelebritiesDataset/**: Example of sorted output showing how the system organizes faces by person
  - Each subfolder contains images recognized as that person
  - Unknown faces are grouped separately

### `sample_data/`
- **4CelebritiesPreset/**: Sample preset folder with known faces (Ben, Madonna, Mindy, etc.)
- **4CelebritiesDataset/**: Sample input dataset for testing

## How to Use

These materials demonstrate:
1. **Accuracy**: The confusion matrix and metrics show the system's performance
2. **Organization**: Sample output shows how faces are automatically sorted
3. **Testing**: Sample data allows others to test the system

