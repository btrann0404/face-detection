import matplotlib.pyplot as plt
import numpy as np
import sys

def parse_evaluation_results(file_paths):
    """Parses multiple evaluation result files and extracts threshold values & metrics."""
    thresholds = []
    ari_scores = []
    nmi_scores = []
    precision_scores = []
    recall_scores = []
    f1_scores = []
    pairwise_errors = []

    for file_path in file_paths:
        with open(file_path, 'r') as file:
            lines = file.readlines()

        threshold = None
        ari = None
        nmi = None
        precision = None
        recall = None
        f1 = None
        pairwise_error = None

        for line in lines:
            if "Threshold Value Used:" in line:
                threshold = float(line.split(":")[1].strip())
            elif "Adjusted Rand Index (ARI):" in line:
                ari = float(line.split(":")[1].strip())
            elif "Normalized Mutual Information (NMI):" in line:
                nmi = float(line.split(":")[1].strip())
            elif "Precision:" in line:
                precision = float(line.split(":")[1].strip())
            elif "Recall:" in line:
                recall = float(line.split(":")[1].strip())
            elif "F1 Score:" in line:
                f1 = float(line.split(":")[1].strip())
            elif "Pairwise Error Rate:" in line:
                pairwise_error = float(line.split(":")[1].split("(")[0].strip())  # Extract only the error rate

        # Ensure all values are present before adding them to lists
        if None not in [threshold, ari, nmi, precision, recall, f1, pairwise_error]:
            thresholds.append(threshold)
            ari_scores.append(ari)
            nmi_scores.append(nmi)
            precision_scores.append(precision)
            recall_scores.append(recall)
            f1_scores.append(f1)
            pairwise_errors.append(pairwise_error)

    return thresholds, ari_scores, nmi_scores, precision_scores, recall_scores, f1_scores, pairwise_errors

def plot_evaluation_results(thresholds, ari, nmi, precision, recall, f1, pairwise_error):
    """Plots evaluation metrics against threshold values."""
    plt.figure(figsize=(12, 6))

    # Sort thresholds and corresponding values for correct plotting
    sorted_indices = np.argsort(thresholds)
    thresholds = np.array(thresholds)[sorted_indices]
    ari = np.array(ari)[sorted_indices]
    nmi = np.array(nmi)[sorted_indices]
    precision = np.array(precision)[sorted_indices]
    recall = np.array(recall)[sorted_indices]
    f1 = np.array(f1)[sorted_indices]
    pairwise_error = np.array(pairwise_error)[sorted_indices]

    # Plot ARI, NMI, Precision, Recall, and F1 Score
    plt.plot(thresholds, ari, marker='o', linestyle='-', label="ARI (Adjusted Rand Index)")
    plt.plot(thresholds, nmi, marker='s', linestyle='-', label="NMI (Normalized Mutual Info)")
    plt.plot(thresholds, precision, marker='^', linestyle='-', label="Precision")
    plt.plot(thresholds, recall, marker='v', linestyle='-', label="Recall")
    plt.plot(thresholds, f1, marker='d', linestyle='-', label="F1 Score")

    # Secondary axis for Pairwise Error Rate
    plt.twinx()
    plt.plot(thresholds, pairwise_error, marker='x', linestyle='--', color='r', label="Pairwise Error Rate")

    plt.xlabel("Threshold Value")
    plt.ylabel("Score")
    plt.title("Evaluation Metrics vs. Threshold Value")
    plt.legend(loc="upper left")
    plt.grid(True)

    plt.show()

if len(sys.argv) < 2:
    print("Usage: python3 plot_evaluations.py <evaluation_results_1.txt> <evaluation_results_2.txt> ...")
    sys.exit(1)

file_paths = sys.argv[1:]  # Get file paths from command-line arguments

# Parse and plot results
thresholds, ari, nmi, precision, recall, f1, pairwise_error = parse_evaluation_results(file_paths)
plot_evaluation_results(thresholds, ari, nmi, precision, recall, f1, pairwise_error)
