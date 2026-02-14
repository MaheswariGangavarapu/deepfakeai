"""Face extraction module for deepfake detection"""
import cv2
import os

def extract_faces(frames_folder="frames", faces_folder="faces", min_face_size=100, padding=40):
    """
    Extract the largest face from each frame with padding.
    
    Args:
        frames_folder (str): Path to folder containing extracted frames
        faces_folder (str): Path to folder where extracted faces will be saved
        min_face_size (int): Minimum face width/height to consider
        padding (int): Padding around detected face
    
    Returns:
        list: List of tuples (frame_name, face_path) for extracted faces
    """
    os.makedirs(faces_folder, exist_ok=True)

    # Load face detection cascade classifier
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    if not os.path.exists(cascade_path):
        raise FileNotFoundError(f"Cascade classifier not found at {cascade_path}")
    
    face_cascade = cv2.CascadeClassifier(cascade_path)

    face_data = []  # List of (frame_name, face_path)
    saved_faces = 0
    frame_files = sorted([f for f in os.listdir(frames_folder) if f.endswith(('.jpg', '.png', '.jpeg'))])

    for frame_file in frame_files:
        frame_path = os.path.join(frames_folder, frame_file)
        
        try:
            img = cv2.imread(frame_path)
            if img is None:
                continue

            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # Detect faces
            faces = face_cascade.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(min_face_size, min_face_size)
            )

            if len(faces) > 0:
                # Take largest face by area
                x, y, w, h = max(faces, key=lambda rect: rect[2] * rect[3])

                # Validate face size
                if w < min_face_size or h < min_face_size:
                    continue

                # Add padding while respecting image bounds
                x1 = max(0, x - padding)
                y1 = max(0, y - padding)
                x2 = min(img.shape[1], x + w + padding)
                y2 = min(img.shape[0], y + h + padding)

                face_img = img[y1:y2, x1:x2]

                if face_img.size > 0 and face_img.shape[0] > 0 and face_img.shape[1] > 0:
                    face_filename = f"face_{saved_faces}.jpg"
                    face_path = os.path.join(faces_folder, face_filename)
                    
                    # Save as RGB for proper preprocessing
                    face_bgr = cv2.cvtColor(face_img, cv2.COLOR_BGR2RGB)
                    cv2.imwrite(face_path, face_img)  # Save in BGR format
                    
                    face_data.append((face_filename, face_path))
                    saved_faces += 1
        
        except Exception as e:
            # Skip problematic frames but continue processing
            continue

    return face_data
