from ultralytics import YOLO

model = YOLO("../outputs/silkworm_segmentation/weights/best.pt")

results = model.predict(

    source="../dataset/images/test",

    conf=0.25,

    save=True,

    project="../outputs/predictions"

)

print("Prediction completed")