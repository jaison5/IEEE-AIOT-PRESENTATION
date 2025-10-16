from ultralytics import YOLO

model = YOLO("models/11n-3.pt")
results = model.predict(source="datasets/20250105/train/images/S__14393355.jpg", conf=0.1, save=True, show=True)
