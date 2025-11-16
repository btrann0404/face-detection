import os
import sys
from face_sorter import define_faces
from config import DEFAULT_INPUT_FOLDER, DEFAULT_PRESET_FOLDER

def main():
    # If you have DEFAULT_INPUT_FOLDER set to "define_faces" in config.py,
    # this will default to using define_faces as the input folder.
    if len(sys.argv) > 2:
        define_folder = sys.argv[1]
        preset_folder = sys.argv[2]
    else:
        define_folder = DEFAULT_INPUT_FOLDER
        preset_folder = DEFAULT_PRESET_FOLDER

    if not os.path.exists(define_folder):
        print(f"Define faces folder '{define_folder}' not found!")
        return

    show_faces = input("Show histogram of embedding distance (y/n)?")
    if show_faces =="y":
        show_faces = True
    else:
         show_faces = False

    define_faces(define_folder=define_folder, preset_folder=preset_folder, show_plot = show_faces)

if __name__ == "__main__":
    main()
