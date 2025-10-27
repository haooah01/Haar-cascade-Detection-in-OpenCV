from __future__ import print_function
import os

# Car detection and annotation script
import cv2

# Use absolute base path so files are resolved reliably regardless of CWD
BASE = os.path.dirname(os.path.abspath(__file__))

# === CONFIGURATION ===
image_files = [os.path.join(BASE, "car3.PNG"), os.path.join(BASE, "pictures", "vietnam_traffic.PNG")]  # Use robust path handling
cascade_path = os.path.join(BASE, "cars.xml")  # Use the cascade file in the workspace root
student_name = "Tran The Hao"  # <-- Change to your full name

# Detection tuning to reduce false positives on crowded scenes
DETECTION_SCALE_FACTOR = 1.05
DETECTION_MIN_NEIGHBORS = 6
DETECTION_MIN_SIZE_PX = 120
DETECTION_MIN_SIZE_RATIO = 0.2  # relative to shortest image side

# Optional DNN detector (MobileNet-SSD) for higher accuracy on complex scenes
DNN_PROTOTXT = os.path.join(BASE, "models", "MobileNetSSD_deploy.prototxt")
DNN_MODEL = os.path.join(BASE, "models", "MobileNetSSD_deploy.caffemodel")
DNN_CONF_THRESHOLD = 0.3
DNN_MIN_BOX_AREA = 5000
DNN_TARGET_IDS = {
    6: "bus",
    7: "car",
    14: "motorbike",
    19: "train",
}


def load_dnn_model():
    """Load DNN if the model artifacts are available on disk."""
    if not (os.path.exists(DNN_PROTOTXT) and os.path.exists(DNN_MODEL)):
        print("DNN model files not found, using Haar cascade only.")
        return None
    try:
        net = cv2.dnn.readNetFromCaffe(DNN_PROTOTXT, DNN_MODEL)
        print("Loaded MobileNet-SSD model for vehicle detection.")
        return net
    except Exception as exc:
        print(f"Failed to load DNN model ({exc}), falling back to Haar cascade.")
        return None


def detect_with_dnn(img, net, conf_threshold=DNN_CONF_THRESHOLD):
    """Run MobileNet-SSD forward pass and collect vehicle detections."""
    if net is None:
        return []
    h, w = img.shape[:2]
    blob = cv2.dnn.blobFromImage(img, scalefactor=0.007843, size=(300, 300), mean=127.5, swapRB=True)
    net.setInput(blob)
    detections = net.forward()
    results = []
    for i in range(detections.shape[2]):
        confidence = float(detections[0, 0, i, 2])
        class_id = int(detections[0, 0, i, 1])
        if confidence < conf_threshold or class_id not in DNN_TARGET_IDS:
            continue
        x1 = max(0, min(w - 1, int(detections[0, 0, i, 3] * w)))
        y1 = max(0, min(h - 1, int(detections[0, 0, i, 4] * h)))
        x2 = max(0, min(w - 1, int(detections[0, 0, i, 5] * w)))
        y2 = max(0, min(h - 1, int(detections[0, 0, i, 6] * h)))
        box_w, box_h = x2 - x1, y2 - y1
        if box_w <= 0 or box_h <= 0 or (box_w * box_h) < DNN_MIN_BOX_AREA:
            continue
        results.append(
            {
                "box": (x1, y1, box_w, box_h),
                "confidence": confidence,
                "label": DNN_TARGET_IDS[class_id],
                "source": "dnn",
            }
        )
    return results


def detect_with_cascade(gray, cascade, min_sz):
    """Fallback Haar cascade detection."""
    cars = cascade.detectMultiScale(
        gray,
        scaleFactor=DETECTION_SCALE_FACTOR,
        minNeighbors=DETECTION_MIN_NEIGHBORS,
        minSize=(min_sz, min_sz),
    )
    return [
        {
            "box": (int(x), int(y), int(w), int(h)),
            "confidence": None,
            "label": "car",
            "source": "cascade",
        }
        for (x, y, w, h) in cars
    ]


def _iou(box_a, box_b):
    """Compute IoU between two boxes defined as (x, y, w, h)."""
    ax1, ay1, aw, ah = box_a
    bx1, by1, bw, bh = box_b
    ax2, ay2 = ax1 + aw, ay1 + ah
    bx2, by2 = bx1 + bw, by1 + bh

    inter_x1, inter_y1 = max(ax1, bx1), max(ay1, by1)
    inter_x2, inter_y2 = min(ax2, bx2), min(ay2, by2)
    inter_w = max(0, inter_x2 - inter_x1)
    inter_h = max(0, inter_y2 - inter_y1)
    inter_area = inter_w * inter_h
    if inter_area == 0:
        return 0.0
    area_a = aw * ah
    area_b = bw * bh
    union = area_a + area_b - inter_area
    if union <= 0:
        return 0.0
    return inter_area / union


def merge_detections(primary, secondary, iou_threshold=0.4):
    """Keep secondary detections only when they add new information."""
    merged = list(primary)
    for det in secondary:
        if all(_iou(det["box"], existing["box"]) < iou_threshold for existing in merged):
            merged.append(det)
    return merged

def detect_and_annotate(image_path, cascade, dnn_net, student_name, output_path):
    img = cv2.imread(image_path)
    if img is None:
        # fallback: try loading with Pillow and convert to BGR numpy array
        try:
            from PIL import Image
            import numpy as np
            pil_img = Image.open(image_path).convert('RGB')
            arr = np.array(pil_img)
            # convert RGB to BGR for OpenCV
            img = arr[:, :, ::-1].copy()
            print(f"Loaded {image_path} via Pillow fallback")
        except Exception as e:
            print(f"Failed to open {image_path}: {e}")
            return
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    h_gray, w_gray = gray.shape[:2]
    min_side = min(h_gray, w_gray)
    min_sz = max(DETECTION_MIN_SIZE_PX, int(min_side * DETECTION_MIN_SIZE_RATIO))

    detections = detect_with_dnn(img, dnn_net)
    cascade_detections = detect_with_cascade(gray, cascade, min_sz) if cascade is not None else []
    if detections:
        detections = merge_detections(detections, cascade_detections)
    else:
        detections = cascade_detections

    detections.sort(key=lambda det: det["box"][2] * det["box"][3], reverse=True)

    if not detections:
        print(f"No vehicles detected in {os.path.basename(image_path)}")
    else:
        print(
            f"Detected {len(detections)} vehicle(s) in {os.path.basename(image_path)} "
            f"using {', '.join(sorted({det['source'] for det in detections}))}"
        )

    for idx, det in enumerate(detections, 1):
        x, y, w, h = det["box"]
        color = (0, 255, 0) if det["source"] == "dnn" else (0, 165, 255)
        cv2.rectangle(img, (x, y), (x + w, y + h), color, 2)
        # Vehicle label with confidence when available
        label = det["label"]
        if det["confidence"] is not None:
            label = f"{label} {det['confidence']:.2f}"
        label_origin = (x, max(25, y - 10))
        cv2.putText(img, label, label_origin, cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2, cv2.LINE_AA)
        # Draw number at center for compatibility with existing review rubric
        center = (x + w // 2 - 10, y + h // 2 + 10)
        cv2.putText(img, str(idx), center, cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2, cv2.LINE_AA)
    # Add student name box
    h_img, w_img = img.shape[:2]
    box_h, box_w = 40, 320
    box_x, box_y = 10, h_img - box_h - 10
    cv2.rectangle(img, (box_x, box_y), (box_x + box_w, box_y + box_h), (255, 255, 255), -1)
    cv2.putText(img, student_name, (box_x + 10, box_y + 28), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2, cv2.LINE_AA)
    cv2.imwrite(output_path, img)
    print(f"Saved result to {output_path}")

def main():
    cascade = None
    if os.path.exists(cascade_path):
        cascade = cv2.CascadeClassifier(cascade_path)
        if cascade.empty():
            print(f"Failed to load cascade data from {cascade_path}, disabling cascade detector.")
            cascade = None
    else:
        print(f"Cascade file not found: {cascade_path}")

    dnn_net = load_dnn_model()
    if cascade is None and dnn_net is None:
        print("No detector available (cascade and DNN missing). Abort.")
        return

    # ensure results directory exists
    results_dir = os.path.join(BASE, 'results')
    os.makedirs(results_dir, exist_ok=True)
    for img_file in image_files:
        if not os.path.exists(img_file):
            print(f"Image not found: {img_file}")
            continue
        output_file = os.path.join(results_dir, f"result_{os.path.splitext(os.path.basename(img_file))[0]}.jpg")
        detect_and_annotate(img_file, cascade, dnn_net, student_name, output_file)

if __name__ == "__main__":
    main()
