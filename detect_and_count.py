from ultralytics import YOLO
import cv2
import numpy as np

# Load trained model
model = YOLO("outputs/silkworm_segmentation/weights/best.pt")

def compute_iou(mask1, mask2):
    intersection = np.logical_and(mask1, mask2).sum()
    union = np.logical_or(mask1, mask2).sum()
    return intersection / union if union != 0 else 0

def process_image(image_path):

    img = cv2.imread(image_path)
    results = model(image_path)[0]

    masks = results.masks.data.cpu().numpy() if results.masks else []

    total_worms = len(masks)
    overlapping = set()

    # Compare every pair
    for i in range(len(masks)):
        for j in range(i+1, len(masks)):
            iou = compute_iou(masks[i], masks[j])
            if iou > 0.2:
                overlapping.add(i)
                overlapping.add(j)

    # Draw results
    for idx, mask in enumerate(masks):

        colored = np.zeros_like(img, dtype=np.uint8)

        if idx in overlapping:
            color = (0, 0, 255)  # Red
        else:
            color = (0, 255, 0)  # Green

        colored[mask.astype(bool)] = color
        img = cv2.addWeighted(img, 1, colored, 0.5, 0)

    # Display counts
    cv2.putText(img, f"Total Worms: {total_worms}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)

    cv2.putText(img, f"Overlapping Worms: {len(overlapping)}", (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)

    return img

# Run test
if __name__ == "__main__":
    output = process_image("dataset/images/test/sample.jpg")
    cv2.imshow("Result", output)
    cv2.waitKey(0)
    cv2.destroyAllWindows()