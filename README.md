Image Timestamp Extraction & Independent Event Filtering
========================================================

This repository contains Python scripts to:

1. Extract timestamps from image metadata (EXIF)
2. Filter independent events from camera trap CSV data and copy the corresponding images

These scripts are designed for ecological camera trap datasets, where identifying independent animal detections is essential.

Repository Structure
-------------------
.
├── extract_timestamps.py          # Extract image capture timestamps from EXIF
├── filter_independent_events.py   # Filter independent events from CSV and copy images
├── README.txt                     # This file


Dependencies
------------
Python 3 with the following libraries:

- pandas
- Pillow
- os
- shutil
- datetime

Install dependencies using pip:

pip install pandas pillow

1. Extract Image Timestamps
---------------------------
Script: extract_timestamps.py

Description: Extracts the 'DateTimeOriginal' field from image EXIF metadata and outputs the capture timestamp.

Usage:

from extract_timestamps import get_image_timestamp
import os

folder_path = "path_to_your_images"

for filename in os.listdir(folder_path):
    if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
        file_path = os.path.join(folder_path, filename)
        timestamp = get_image_timestamp(file_path)
        print(f"{filename}: {timestamp}")

Output: Prints the capture time for each image.
Note: PNG images may not contain EXIF timestamps.

2. Filter Independent Events
----------------------------
Script: filter_independent_events.py

Description: Reads a CSV containing camera trap data, identifies independent events for each species and camera, and copies the corresponding images to an output folder.

CSV Requirements:

- Image ID      : image filename
- Camera ID     : camera trap identifier
- Species       : species name
- Capture Date  : date of capture (YYYY-MM-DD)
- Capture Time  : time of capture (HH:MM:SS)

Usage Example:

from filter_independent_events import filter_events

csv_path = r"E:\myj\zp\C22\C22_results.csv"
source_image_folder = r"E:\myj\zp\C22"
output_folder = r"E:\myj\DLSJ\C22"

filter_events(csv_path, source_image_folder, output_folder)

Features:

- Combines date and time columns into a single timestamp
- Sorts data by Camera ID, Species, and datetime
- Filters independent events based on a minimum interval (default: 30 minutes)
- Saves a CSV of independent events
- Copies images corresponding to independent events to a specified folder

Customization
-------------
- Interval for independent events: default is 30 minutes; can be changed in the script
- Output CSV encoding: UTF-8 with BOM for Excel compatibility

Notes
-----
- Ensure that the image filenames in the CSV match the actual files in your source folder
- Scripts are tested on Windows; adjust paths if using Linux/macOS
- PNG images usually lack EXIF 'DateTimeOriginal'; convert to JPEG if timestamps are required

License
-------
MIT License – free for academic and personal use
