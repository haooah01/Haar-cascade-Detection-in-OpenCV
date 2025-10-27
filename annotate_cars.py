import cv2
import os
import numpy as np

# === CONFIGURATION ===
STUDENT_NAME = "Nguyen Van A"  # Change to your full name if needed
CASCADE_PATH = os.path.join(os.path.dirname(__file__), 'cars.xml')
IMAGES = [
    (os.path.join('pictures', 'car3.PNG'), 'car3_annotated.jpg'),
    (os.path.join('pictures', 'vietnam_traffic.PNG'), 'vietnam_traffic_annotated.jpg'),
]

# === DETECTION AND ANNOTATION ===
def detect_and_annotate(image_path, cascade, student_name, output_path):
    img = cv2.imread(image_path)
    if img is None:
        print(f"Failed to open {image_path}")
        return False
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cars = cascade.detectMultiScale(gray, 1.1, 3)
    for idx, (x, y, w, h) in enumerate(cars, 1):
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
        # Center the ID number
        text = str(idx)
        (tw, th), baseline = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 1, 2)
        center_x = x + w // 2 - tw // 2
        center_y = y + h // 2 + th // 2
        cv2.putText(img, text, (center_x, center_y), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2, cv2.LINE_AA)
    # Add student name label at bottom-left
    h_img, w_img = img.shape[:2]
    label = student_name
    (lw, lh), baseline = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 1, 2)
    box_h, box_w = lh + baseline + 16, lw + 32
    box_x, box_y = 10, h_img - box_h - 10
    cv2.rectangle(img, (box_x, box_y), (box_x + box_w, box_y + box_h), (255, 255, 255), -1)
    cv2.putText(img, label, (box_x + 16, box_y + box_h - baseline - 8), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2, cv2.LINE_AA)
    cv2.imwrite(output_path, img)
    print(f"Saved result to {output_path}")
    return True

def main():
    if not os.path.exists(CASCADE_PATH):
        print(f"Cascade file not found: {CASCADE_PATH}")
        return
    cascade = cv2.CascadeClassifier(CASCADE_PATH)
    for img_path, out_name in IMAGES:
        if not os.path.exists(img_path):
            print(f"Image not found: {img_path}")
            continue
        detect_and_annotate(img_path, cascade, STUDENT_NAME, out_name)

if __name__ == "__main__":
    main()
