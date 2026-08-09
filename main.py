# ==========================================
# FACE RECOGNITION ATTENDANCE SYSTEM
# Part 1
# ==========================================

import cv2
import face_recognition
import os
import csv
import time
import pygame
import sqlite3
from datetime import datetime
import numpy as np

# ==========================================
# INITIALIZE PYGAME
# ==========================================

pygame.mixer.init()

sound_path = os.path.join("sounds", "success.mp3")

# ==========================================
# FOLDERS
# ==========================================

IMAGE_FOLDER = "images"
UNKNOWN_FOLDER = "unknown_faces"
ATTENDANCE_FILE = "attendance.csv"

# Create folders if they don't exist
os.makedirs(UNKNOWN_FOLDER, exist_ok=True)

# ==========================================
# LOAD KNOWN FACES
# ==========================================

known_face_encodings = []
known_face_names = []

print("Loading Images...")

for file in os.listdir(IMAGE_FOLDER):

    file_path = os.path.join(IMAGE_FOLDER, file)

    # Skip folders
    if not os.path.isfile(file_path):
        continue

    # Only image files
    if file.lower().endswith((".jpg", ".jpeg", ".png")):

        image = face_recognition.load_image_file(file_path)

        encodings = face_recognition.face_encodings(image)

        if len(encodings) > 0:

            known_face_encodings.append(encodings[0])

            known_face_names.append(
                os.path.splitext(file)[0]
            )

            print(f"Loaded : {file}")

print("Finished Loading Images")
print("----------------------------------")

# ==========================================
# CREATE ATTENDANCE FILE
# ==========================================

if not os.path.exists(ATTENDANCE_FILE):

    with open(ATTENDANCE_FILE, "w", newline="") as f:

        writer = csv.writer(f)

        writer.writerow(["Name", "Date", "Time"])


def saveAttendanceDatabase(name, date, current_time):

    connection = sqlite3.connect("attendance.db")

    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO attendance(name,date,time) VALUES(?,?,?)",
        (name, date, current_time)
    )

    connection.commit()

    connection.close()
# ==========================================
# ATTENDANCE FUNCTION
# ==========================================

def markAttendance(name):

    today = datetime.now().strftime("%d-%m-%Y")
    current_time = datetime.now().strftime("%H:%M:%S")

    already_marked = False

    with open(ATTENDANCE_FILE, "r", newline="") as f:

        reader = csv.reader(f)

        next(reader)

        for row in reader:

            if len(row) >= 2:

                if row[0] == name and row[1] == today:

                    already_marked = True
                    break

    if not already_marked:

        with open(ATTENDANCE_FILE, "a", newline="") as f:

            writer = csv.writer(f)

            writer.writerow(
                [name, today, current_time]
            )
            saveAttendanceDatabase(name, today, current_time)

        print(f"{name} Attendance Marked")

        if os.path.exists(sound_path):

            pygame.mixer.music.load(sound_path)
            pygame.mixer.music.play()

# ==========================================
# CAMERA SETUP
# ==========================================

camera = cv2.VideoCapture(0)

camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

# ==========================================
# VARIABLES
# ==========================================

last_unknown_save = 0

print("Camera Started...")
print("----------------------------------")
# ==========================================
# MAIN LOOP
# ==========================================

while True:

    success, frame = camera.read()

    if not success:
        print("Unable to access camera.")
        break

    # Mirror image
    frame = cv2.flip(frame, 1)

    # Convert BGR to RGB
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Detect faces
    face_locations = face_recognition.face_locations(rgb)

    face_encodings = face_recognition.face_encodings(
        rgb,
        face_locations
    )

    # Process every detected face
    for face_encoding, face_location in zip(face_encodings, face_locations):

        top, right, bottom, left = face_location

        matches = face_recognition.compare_faces(
            known_face_encodings,
            face_encoding
        )

        face_distances = face_recognition.face_distance(
            known_face_encodings,
            face_encoding
        )

        name = "Unknown"

        # -----------------------------
        # KNOWN FACE
        # -----------------------------
        if len(face_distances) > 0:

            best_match = np.argmin(face_distances)

            if matches[best_match] and face_distances[best_match] < 0.45:

                name = known_face_names[best_match]

                # Attendance
                markAttendance(name)

                # Green Rectangle
                cv2.rectangle(
                    frame,
                    (left, top),
                    (right, bottom),
                    (0, 255, 0),
                    2
                )

                # Name
                cv2.putText(
                    frame,
                    f"{name} - Present",
                    (left, top - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 255, 0),
                    2
                )

            else:

                # -----------------------------
                # UNKNOWN FACE
                # -----------------------------
                cv2.rectangle(
                    frame,
                    (left, top),
                    (right, bottom),
                    (0, 0, 255),
                    2
                )

                cv2.putText(
                    frame,
                    "Unknown",
                    (left, top - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 0, 255),
                    2
                )

                # Save every 5 seconds
                current_time = time.time()

                if current_time - last_unknown_save > 5:

                    face = frame[top:bottom, left:right]

                    filename = os.path.join(
                        UNKNOWN_FOLDER,
                        f"unknown_{int(current_time)}.jpg"
                    )

                    if face.size != 0:
                        cv2.imwrite(filename, face)
                        print("Unknown face saved.")

                    last_unknown_save = current_time

        else:

            # No known faces loaded
            cv2.rectangle(
                frame,
                (left, top),
                (right, bottom),
                (0, 0, 255),
                2
            )

            cv2.putText(
                frame,
                "Unknown",
                (left, top - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 0, 255),
                2
            )

    # ==========================================
    # SHOW CAMERA
    # ==========================================

    cv2.imshow(
        "Face Recognition Attendance System",
        frame
    )

    # Press Q to Quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
# ==========================================
# OPTIONAL: SHOW DATE & TIME
# ==========================================

    current_datetime = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    cv2.putText(
        frame,
        current_datetime,
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

# ==========================================
# OPTIONAL: SHOW NUMBER OF FACES
# ==========================================

    face_count = len(face_locations)

    cv2.putText(
        frame,
        f"Faces Detected : {face_count}",
        (10, 65),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 0),
        2
    )

# ==========================================
# OPTIONAL: SHOW FPS
# ==========================================

    current_time = time.time()

    if 'prev_time' not in globals():
     prev_time = current_time

     time_diff = current_time - prev_time

    if time_diff > 0:
      fps = 1 / time_diff
    else:
     fps = 0

    prev_time = current_time

    cv2.putText(
        frame,
        f"FPS : {int(fps)}",
        (10, 100),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 255),
        2
    )

# ==========================================
# EXIT
# ==========================================

camera.release()

cv2.destroyAllWindows()

pygame.quit()

print("----------------------------------")
print("Program Closed Successfully")
print("----------------------------------")