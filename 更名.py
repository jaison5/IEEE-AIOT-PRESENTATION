import os

paths = [
    "B:/PycharmProjects/yoloV8/datasets/20250105/train/labels.cache",
    "B:/PycharmProjects/yoloV8/datasets/20250105/valid/labels.cache"
]

for p in paths:
    if os.path.exists(p):
        os.remove(p)


