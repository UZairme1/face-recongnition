import cv2
import face_recognition

# Load an image
image = face_recognition.load_image_file("sample.jpg")

# Find all face locations
face_locations = face_recognition.face_locations(image)

print(f"Found {len(face_locations)} face(s) in the image.")

# Draw rectangles around faces
for top, right, bottom, left in face_locations:
    cv2.rectangle(image, (left, top), (right, bottom), (0, 255, 0), 2)

# Convert to BGR for OpenCV and show
image_bgr = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
cv2.imshow("Faces found", image_bgr)
cv2.waitKey(0)
cv2.destroyAllWindows()
