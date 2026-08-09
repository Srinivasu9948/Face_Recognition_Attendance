import cv2
import os

# Create images folder if it doesn't exist
os.makedirs("images", exist_ok=True)

# Ask for person's name
name = input("Enter person's name: ").strip()

if not name:
    print("Invalid name!")
    exit()

camera = cv2.VideoCapture(0)

print("Press 'S' to save the face.")
print("Press 'Q' to quit.")

while True:

    success, frame = camera.read()

    if not success:
        break

    cv2.putText(
        frame,
        "Press S to Save | Q to Quit",
        (20, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2
    )

    cv2.imshow("Register Face", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord("s"):

        filename = os.path.join("images", f"{name}.jpg")

        cv2.imwrite(filename, frame)

        print(f"{name} saved successfully!")

        break

    elif key == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()