Haar-cascade Detection in OpenCV

This folder contains a simple OpenCV C++ example that detects faces and eyes using Haar cascades.

Files added:
- `face_detection.cpp` — main C++ program (uses OpenCV CascadeClassifier)
- `CMakeLists.txt` — simple CMake file to build the executable
- `fetch_cascades.ps1` — PowerShell helper to download the required Haar cascade XML files into `data/haarcascades`

Getting started (Windows / PowerShell):

1) Ensure OpenCV is installed and available to CMake. If you installed OpenCV via prebuilt binaries, set `OpenCV_DIR` to the appropriate folder when calling CMake.

2) (Optional) Download the Haar cascades automatically by running the included script from the project root in PowerShell:

   .\fetch_cascades.ps1

   This will create `data/haarcascades` and download:
   - `haarcascade_frontalface_alt.xml`
   - `haarcascade_eye_tree_eyeglasses.xml`

3) Build with CMake (out-of-source is recommended):

   mkdir build; cd build
   cmake -G "NMake Makefiles" -DOpenCV_DIR="C:/path/to/opencv/build" ..
   cmake --build .

   Or with Visual Studio generator via CMake GUI / -G "Visual Studio 16 2019" etc.

4) Run the program (from build directory or adjust paths):

   ./face_detection    # uses the default cascade paths: data/haarcascades/...

Tips:
- If the program cannot find the cascade files, pass explicit paths:
  ./face_detection --face_cascade="data/haarcascades/haarcascade_frontalface_alt.xml" --eyes_cascade="data/haarcascades/haarcascade_eye_tree_eyeglasses.xml"

- To use a camera other than device 0, pass `--camera=1` (or another index).

Notes:
- This project was created in the folder named: "Haar-cascade Detection in OpenCV" as requested.
