from utils.file_manager import save_plate_image
from utils.db import insert_violation

# --------------------------------------------------
# FUNCTION: Process a detected number plate
# --------------------------------------------------

def process_detected_plate(plate_image, plate_number):
    """
    Saves the cropped plate image and logs the detected
    license plate number into the database.
    """

    # 1. Save the plate image in /numberplates folder
    saved_path = save_plate_image(plate_image, plate_number)

    # 2. Insert violation record into SQLite database
    insert_violation(plate_number, saved_path)

    print(f"[SUCCESS] Stored violation for: {plate_number}")
    print(f"[IMAGE SAVED] {saved_path}\n")
