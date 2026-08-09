# 🎓 Face Recognition Attendance System

A Python-based Face Recognition Attendance System that automatically identifies registered users, marks their attendance, saves unknown faces, generates attendance reports, and provides a web-based dashboard for monitoring attendance.

## 🚀 Features

- 👤 Face recognition using face_recognition library
- 📸 Real-time webcam face detection
- 👥 Multiple face recognition
- ✅ Automatic attendance marking
- 🔊 Audio notification using Pygame
- 🚫 Unknown face detection
- 📷 Automatic saving of unknown face images
- 🟢 Green box for recognized faces
- 🔴 Red box for unknown faces
- 📄 Attendance stored in CSV format
- 📊 Attendance exported to Excel
- 🗄 SQLite database support
- 🖥️ Flask web dashboard
- 🔎 Search attendance by name
- 📈 Attendance analytics and charts
- 📅 Daily, weekly and monthly attendance statistics
- 🔐 Personal face images protected using .gitignore

## 🛠️ Technologies Used

- Python
- OpenCV
- Face Recognition
- Flask
- Pandas
- Pygame
- OpenPyXL
- SQLite
- HTML
- CSS
- JavaScript
- Chart.js
- Git & GitHub

## 📂 Project Structure

```text
Face_Recognition_Attendance/
│
├── images/
│   └── Registered face images
│
├── unknown_faces/
│   └── Automatically saved unknown faces
│
├── sounds/
│   └── Audio notification files
│
├── main.py
│   └── Face recognition and attendance system
│
├── dashboard.py
│   └── Flask web dashboard
│
├── database.py
│   └── SQLite database operations
│
├── register_face.py
│   └── Register new faces
│
├── export_excel.py
│   └── Export attendance to Excel
│
├── requirements.txt
│   └── Python dependencies
│
├── .gitignore
│   └── Protects private data and unnecessary files
│
└── README.md
    └── Project documentation