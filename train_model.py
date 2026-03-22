from ultralytics import YOLO

def train_model():

    # Load pretrained segmentation model
    model = YOLO("yolov8m-seg.pt")

    # Train
    model.train(
        data="../config/data.yaml",
        epochs=15,          # as per your requirement
        imgsz=640,
        batch=8,
        project="../outputs",
        name="silkworm_segmentation",

        # Improve accuracy
        flipud=0.5,
        fliplr=0.5,
        scale=0.3,
        degrees=10,

        # Optional
        device="cpu"   # change to "cuda" if GPU available
    )

if __name__ == "__main__":
    train_model()