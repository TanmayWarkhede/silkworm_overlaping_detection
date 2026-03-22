import cv2
import os
import numpy as np

image_dir = "dataset/images/all"
label_dir = "dataset/labels/all"

os.makedirs(label_dir, exist_ok=True)

for image_name in os.listdir(image_dir):

    if not image_name.endswith(".jpg"):
        continue

    img_path = os.path.join(image_dir, image_name)
    img = cv2.imread(img_path)

    h, w, _ = img.shape

    # convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # blur to reduce noise
    blur = cv2.GaussianBlur(gray, (5,5), 0)

    # threshold
    _, thresh = cv2.threshold(blur, 120, 255, cv2.THRESH_BINARY_INV)

    # find contours
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    label_lines = []

    for cnt in contours:

        area = cv2.contourArea(cnt)

        # ignore very small areas
        if area < 500:
            continue

        points = cnt.reshape(-1,2)

        normalized_points = []

        for x,y in points:
            normalized_points.append(x / w)
            normalized_points.append(y / h)

        label_line = "0 " + " ".join([str(p) for p in normalized_points])

        label_lines.append(label_line)

    label_name = image_name.replace(".jpg",".txt")
    label_path = os.path.join(label_dir,label_name)

    with open(label_path,"w") as f:
        f.write("\n".join(label_lines))

print("Auto annotation complete!")  