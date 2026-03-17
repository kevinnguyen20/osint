# pip install --upgrade pip setuptools wheel
# pip install face-recognition opencv-python numpy

# Alternative: https://github.com/GONZOsint/deepfaceui.git
# pip install flask opencv-python numpy requests deepface werkzeug
# Open the browser: http://127.0.0.1:5000

# Another alternative: Tsurigi Linux
# Website: https://tsurigi-linux.org

import face_recognition
import os
import numpy as np

DATASET_PATH = "known"
UNKNOWN_PATH = "unknown"

VALID_EXTENSIONS = (".jpg", ".jpeg", ".png")
known_encodings = []
known_names = []

for person in os.listdir(DATASET_PATH):
  person_path = os.path.join(DATASET_PATH, person)
  if not os.path.isdir(person_path):
    continue

  for image_file in os.listdir(person_path):
    if not image_file.lower().endswith(VALID_EXTENSIONS):
      continue

    img_path = os.path.join(person_path, image_file)
    try:
      img = face_recognition.load_image_file(img_path)
      encodings = face_recognition.face_encodings(img)
      if len(encodings) > 0:
        known_encodings.append(encodings[0])
        known_names.append(person)
    except Exception as e:
      print(f"[-] File {img_path} could not be loaded: {e}")

print(f"[+] {len(known_encodings)} known faces loaded.")

for test_image in os.listdir(UNKNOWN_PATH):
  if not test_image.lower().endswith(VALID_EXTENSIONS):
    continue

  img_path = os.path.join(UNKNOWN_PATH, test_image)
  try:
    img = face_recognition.load_image_file(img_path)
  except Exception as e:
    print(f"[-] Cannot open file {img_path}: {e}") 
    continue

  # Return list of face encodings found in the image
  encodings = face_recognition.face_encodings(img)
  if len(encodings) == 0:
    continue

  for face_encoding in encodings:
    distances = face_recognition.face_distance(known_encodings, face_encoding)
    best_match_index = np.argmin(distances)

    if distances[best_match_index] < 0.6:
      name = known_names[best_match_index]
      print(f"{test_image} -> {name} (Distance: {distances[best_match_index]:.3f})")
