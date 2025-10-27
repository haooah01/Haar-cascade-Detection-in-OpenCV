cmake_minimum_required(VERSION 3.5)
project(HaarCascadeDetection)

find_package(OpenCV REQUIRED)

add_executable(face_detection face_detection.cpp)

target_link_libraries(face_detection ${OpenCV_LIBS})
