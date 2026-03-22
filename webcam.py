import cv2
from detect_and_count import process_image

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Save temp frame
    temp_path = "temp.jpg"
    cv2.imwrite(temp_path, frame)

    result = process_image(temp_path)

    cv2.imshow("Webcam Detection", result)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()