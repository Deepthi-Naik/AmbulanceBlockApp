import cv2
import os
from datetime import datetime

NUMBER_PLATE_DIR = "numberplates"

def save_plate_image(plate_image, plate_number):
    # Create folder if missing
    if not os.path.exists(NUMBER_PLATE_DIR):
        os.makedirs(NUMBER_PLATE_DIR)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{plate_number}_{timestamp}.jpg"
    filepath = os.path.join(NUMBER_PLATE_DIR, filename)

    cv2.imwrite(filepath, plate_image)

    return filepath
