# Haar-cascade-Detection-in-OpenCV

Vehicle and face detection experiments built with OpenCV. The project started from classic Haar cascade samples and now includes a hybrid detection pipeline that pairs Haar cascades with a MobileNet-SSD DNN to improve vehicle localisation on challenging traffic scenes.

## Project layout

- `detect_cars.py` — main script that detects and annotates vehicles for a list of images. It automatically switches to the DNN model (`models/`) when available and falls back to the Haar cascade otherwise.
- `detect_image.py` — quick helper to run the Haar cascade over a single image and preview detection windows.
- `annotate_cars.py` — utility that replays stored detection metadata and writes numbered bounding boxes.
- `face_detection.cpp` / `face_detection.py` — original Haar cascade face detection samples (C++ and Python) that demonstrate the classic use case.
- `data/haarcascades/` — collection of XML cascade files used by the samples.
- `results/` — generated visualisations for the current demo images.
- `FINAL RESULT/` — captures used in the accompanying report.

## Dependencies

- Python 3.8+ with OpenCV (`pip install opencv-python`).
- Optional: Pillow and NumPy for robust image loading when paths contain Unicode characters or non-standard encodings.
- For the C++ sample: a compiler with CMake support and an OpenCV installation available on the system.

## Running the vehicle demo

```powershell
cd "Haar-cascade Detection in OpenCV"
python detect_cars.py
```

The script reads the configured images (`car3.PNG`, `pictures/vietnam_traffic.PNG`), writes annotated outputs to `results/`, and prints a short summary that states whether detections came from the DNN, the Haar cascade, or both.

### Customising the inputs

- Update `image_files` in `detect_cars.py` with absolute or project-relative paths.
- Replace `student_name` to control the banner drawn into each output frame.
- Adjust `DNN_CONF_THRESHOLD` or `DETECTION_*` constants if you need to tune the detections for different datasets.

## Reproducing the Haar cascade face sample

```powershell
mkdir build
cd build
cmake -G "NMake Makefiles" ..
cmake --build .
.\face_detection.exe --face_cascade ..\data\haarcascades\haarcascade_frontalface_alt.xml
```

Or run the Python variant for a quicker demonstration:

```powershell
python face_detection.py
```

## License

This repository uses the MIT License. See [LICENSE](LICENSE) for details.
