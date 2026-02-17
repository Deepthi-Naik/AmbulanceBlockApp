# verify_project.py
import os, zipfile, sys, subprocess, cv2, traceback

zip_path = "AmbulanceBlockApp.zip"
project_root = "AmbulanceBlockApp"

def list_zip(path):
    if not os.path.exists(path):
        print(f"[ERROR] Zip not found at: {path}")
        return False
    try:
        with zipfile.ZipFile(path,'r') as z:
            print("\n=== FILES INSIDE ZIP ===")
            print("Files in zip:", len(z.namelist()))
            for n in z.namelist():
                print("  ", n)
        return True
    except Exception as e:
        print("[ERROR] reading zip:", e)
        return False

def list_folder(root):
    if not os.path.exists(root):
        print(f"[ERROR] Folder not found: {root}")
        return False
    print(f"\n=== PROJECT FOLDER STRUCTURE: {root} ===")
    for dirpath, dirs, files in os.walk(root):
        rel = os.path.relpath(dirpath, root)
        print(f"\n-- {rel} --")
        for f in files[:50]:
            print("   ", f)
    return True

def check_files(root):
    required = [
        "ambulance_block_detect.py",
        "main.py",
        "yolov8n.pt",
    ]
    print("\n=== CHECKING IMPORTANT FILES ===")
    for r in required:
        exists = os.path.exists(os.path.join(root, r))
        print(f"  {r}: {'FOUND' if exists else 'MISSING'}")

    print("\n=== CHECKING UTILS FOLDER ===")
    print("  utils/db.py:", os.path.exists(os.path.join(root,"utils","db.py")))
    print("  utils/file_manager.py:", os.path.exists(os.path.join(root,"utils","file_manager.py")))
    print("  numberplates folder:", os.path.exists(os.path.join(root,"numberplates")))
    print("  violations.db:", os.path.exists(os.path.join(root,"violations.db")))

def smoke_test_model(root):
    print("\n=== MODEL LOAD TEST ===")
    try:
        from ultralytics import YOLO
    except Exception as e:
        print("  [ERROR] Cannot import ultralytics:", e)
        return
    
    model_candidates = [
        os.path.join(root,"models","license_plate_best.pt"),
        os.path.join(root,"yolov8n.pt"),
        os.path.join(root,"best.pt")
    ]
    for m in model_candidates:
        if os.path.exists(m):
            print("  Trying model:", m)
            try:
                YOLO(m)
                print("   -> SUCCESS: Model loaded")
            except Exception as e:
                print("   -> FAILED to load model:", e)
            return
    print("  No model file found in expected locations.")

def smoke_test_camera():
    print("\n=== WEBCAM SMOKE TEST ===")
    try:
        cap = cv2.VideoCapture(0)
        ok, frame = cap.read()
        if not ok:
            print("  [WARN] Could not capture a frame from webcam.")
        else:
            print("  Webcam OK. Frame captured (shape:", frame.shape, ")")
        cap.release()
    except Exception as e:
        print("  [ERROR] Webcam test failed:", e)
        traceback.print_exc()

if __name__ == "__main__":
    list_zip(zip_path)

    if os.path.exists(project_root):
        list_folder(project_root)
        check_files(project_root)
        smoke_test_model(project_root)
        smoke_test_camera()
    else:
        print(f"\n[INFO] Folder '{project_root}' not found. If unzipped with different name, update project_root variable at top.")

    print("\n=== VERIFICATION COMPLETE ===")
