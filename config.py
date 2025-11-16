# config.py
import os

# Default settings
DEFAULT_INPUT_FOLDER = "4CelebritiesDataset"  # Default folder containing face images
DEFAULT_PRESET_FOLDER = "preset_faces"
# Face recognition threshold
THRESHOLD = 0.9

def get_output_folder(input_folder):
    """Generate output folder name by prepending 'sorted_' to the input folder name"""
    return f"sorted_{os.path.basename(input_folder)}"
