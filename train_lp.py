from roboflow import Roboflow
from ultralytics import YOLO

rf = Roboflow(api_key="zINGrOraXu1Bke3OL3IP")
project = rf.workspace("roboflow-universe-projects").project("license-plate-recognition-rxg4e")
dataset = project.version(4).download("yolov8")

model = YOLO("yolov8n.pt")
model.train(data=dataset.location + "/data.yaml", epochs=10)
