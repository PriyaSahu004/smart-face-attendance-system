# Smart Face Attendance System

An AI-powered Smart Face Attendance System built using Python, OpenCV, and Face Recognition technology that automatically marks entry and exit attendance in real-time using webcam detection.

---

# Features

* Real-time Face Recognition
* Automatic Entry Attendance
* Automatic Exit Attendance
* Unknown Visitor Detection
* Unknown Face Image Saving
* CSV Attendance Logging
* Fullscreen Interactive UI
* Smart Face Encoding System
* Real-time Date & Time Display

---

# Technologies Used

* Python
* OpenCV
* face_recognition
* NumPy
* CSV File Handling
* Computer Vision

---

# Project Structure

```bash
smart-face-attendance-system/
│
├── dataset/
├── static/
├── templates/
├── unknown_visitors/
├── utils/
|  
├── venv/
|  |-> include
|  |-> Lib
|  |-> Scripts
|
├── main.py
├── README.md
├── .gitignore
├── LICENSE
│
├── entry_attendance.csv
├── exit_attendance.csv
├── unknown_log.csv
```

---

# How It Works

1. The system captures live video from the webcam.
2. Known faces are encoded using the face_recognition library.
3. When a face is detected:
   * If matched → attendance is marked.
   * If unknown → image is saved automatically.
4. Entry and Exit attendance are stored separately in CSV files.
5. Unknown visitors are logged with date and time.

---

# Installation

## Clone the Repository

```bash
git clone https://github.com/PriyaSahu004/smart-face-attendance-system.git
```

## Move into the Project Folder

```bash
cd smart-face-attendance-system
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python main.py
```

---

# Requirements

Create a `requirements.txt` file and add:

```txt
opencv-python
face-recognition
numpy
cmake
dlib
```

---

# Dataset Setup

1. Create a folder named:

```bash
dataset
```

2. Add images of known persons inside the folder.

Example:

```bash
dataset/
│
├── priya.jpg
├── rahul.jpg
├── aman.jpg
```

The image filename will be used as the person's name.

---

# Attendance Files

The system automatically creates and updates:

* `entry_attendance.csv`
* `exit_attendance.csv`
* `unknown_log.csv`

---

# Screenshots

Add screenshots inside the `screenshots/` folder and display them here.

Example: Home screen image -

![1778757215067](image/README/1778757215067.png)



---

# Future Improvements

* Database Integration
* Cloud Attendance Storage
* Admin Dashboard
* Mobile App Support
* Voice Notifications
* Email Alerts
* Multi-Camera Support
* Deep Learning Optimization

---

# Learning Outcomes

This project helped in understanding:

* Computer Vision
* Face Recognition
* Real-time Video Processing
* Python Automation
* OpenCV UI Development
* AI-based Attendance Systems

---

# Author

Priya Sahu

GitHub:
https://github.com/PriyaSahu004

---

# License

This project is licensed under the MIT License.

---

# Project Status

Completed and actively improving.
