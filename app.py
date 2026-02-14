import streamlit as st
import os
import cv2
import numpy as np
from statistics import median

from predict import predict_face
from face_crop import extract_faces

# Configure Streamlit page
st.set_page_config(
    page_title="Deepfake Shield",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Configuration
THRESHOLD_FAKE = 80          # Fake threshold (%)
THRESHOLD_REAL = 50          # Real threshold (%)
MIN_FACE_SIZE = 100          # Minimum face size
PADDING = 40                  # Face padding

# Create folders if not exist
for folder in ["uploads", "frames", "faces"]:
    os.makedirs(folder, exist_ok=True)

st.title("🛡️ Deepfake Shield - Advanced Video Detector")
st.write("Upload a video to detect AI-generated deepfakes using deep learning analysis.")
st.divider()

def clear_folder(folder_path):
    """Clear all files in a folder with error handling"""
    try:
        if os.path.exists(folder_path):
            for file in os.listdir(folder_path):
                file_path = os.path.join(folder_path, file)
                if os.path.isfile(file_path):
                    os.remove(file_path)
        return True
    except Exception as e:
        st.error(f"Error clearing folder: {str(e)}")
        return False

def extract_frames(video_path, output_folder="frames"):
    """Extract 1 frame per second from video"""
    try:
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            st.error("Error: Cannot open video file. Ensure it's a valid video format.")
            return 0

        fps = int(cap.get(cv2.CAP_PROP_FPS))
        if fps == 0:
            fps = 25

        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        count = 0
        saved = 0
        progress_bar = st.progress(0)

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            # Save 1 frame per second
            if count % fps == 0:
                frame_name = f"frame_{saved}.jpg"
                frame_path = os.path.join(output_folder, frame_name)
                cv2.imwrite(frame_path, frame)
                saved += 1

            count += 1
            progress = min(count / total_frames, 1.0) if total_frames > 0 else 0
            progress_bar.progress(progress)

        cap.release()
        progress_bar.empty()
        return saved
    
    except Exception as e:
        st.error(f"Error extracting frames: {str(e)}")
        return 0

# Upload video
st.header("📤 Upload Video")
video_file = st.file_uploader(
    "Select a video file",
    type=["mp4", "mov", "avi", "mkv", "flv", "wmv"]
)

if video_file:
    video_path = os.path.join("uploads", video_file.name)

    # Save uploaded video
    with open(video_path, "wb") as f:
        f.write(video_file.read())

    st.success("✅ Video uploaded successfully!")
    
    # Display video
    with st.expander("🎬 Preview uploaded video"):
        st.video(video_path)

    st.divider()
    
    # Button to run full detection
    if st.button("🚀 Run Deepfake Detection", type="primary", use_container_width=True):

        try:
            # Clear old files
            st.info("🧹 Clearing previous analysis...")
            clear_folder("frames")
            clear_folder("faces")

            # Extract frames
            st.info("🎞️ Extracting frames (1 per second)...")
            total_frames = extract_frames(video_path)
            
            if total_frames == 0:
                st.error("❌ Failed to extract frames. Check video format and try again.")
            else:
                st.success(f"✅ Extracted {total_frames} frames")

                # Extract faces
                st.info("🙂 Extracting faces from frames...")
                faces_data = extract_faces("frames", "faces")
                faces_count = len(faces_data)
                
                if faces_count == 0:
                    st.error("❌ No faces detected in the video. Please try another video.")
                else:
                    st.success(f"✅ Extracted {faces_count} face images")
                    
                    st.divider()
                    st.info("🤖 Running Deepfake Prediction Model...")

                    # Predict on all faces with progress bar
                    scores = []
                    face_scores = {}  # Store frame_name: score for top faces
                    
                    progress_bar = st.progress(0)
                    
                    for idx, (file, face_path) in enumerate(faces_data):
                        try:
                            score = predict_face(face_path)
                            scores.append(score)
                            face_scores[file] = score
                        except Exception as e:
                            st.warning(f"⚠️ Could not process {file}: {str(e)}")
                        
                        progress_bar.progress((idx + 1) / faces_count)
                    
                    progress_bar.empty()

                    if len(scores) == 0:
                        st.error("❌ No valid face images found for prediction.")
                    else:
                        # Calculate median instead of mean
                        fake_score_median = median(scores)
                        fake_prob = fake_score_median * 100
                        real_prob = 100 - fake_prob

                        st.divider()
                        st.header("📊 Detection Results")
                        
                        # Create columns for metrics
                        col1, col2 = st.columns(2)
                        with col1:
                            st.metric("🤖 Fake Probability", f"{fake_prob:.2f}%")
                        with col2:
                            st.metric("✅ Real Probability", f"{real_prob:.2f}%")

                        st.divider()

                        # Final Decision with clear classification
                        st.header("🏷️ Classification")
                        if fake_prob >= THRESHOLD_FAKE:
                            st.error(f"⚠️ **LIKELY FAKE/DEEPFAKE** (Confidence: {fake_prob:.2f}%)")
                        elif fake_prob <= THRESHOLD_REAL:
                            st.success(f"✅ **LIKELY REAL** (Confidence: {real_prob:.2f}%)")
                        else:
                            st.warning(f"❓ **UNCERTAIN** (Fake score: {fake_prob:.2f}% - Borderline)")

                        st.divider()

                        # Show top 5 suspicious faces
                        st.header("🔍 Top 5 Suspicious Frames")
                        sorted_faces = sorted(face_scores.items(), key=lambda x: x[1], reverse=True)
                        
                        cols = st.columns(5)
                        for col_idx, (face_file, score) in enumerate(sorted_faces[:5]):
                            with cols[col_idx]:
                                face_path = os.path.join("faces", face_file)
                                if os.path.exists(face_path):
                                    st.image(face_path, use_column_width=True)
                                    st.metric(
                                        f"Rank {col_idx + 1}",
                                        f"{score*100:.1f}%",
                                        delta=None
                                    )
                                    st.caption(face_file)

                        st.divider()
                        
                        # Show all face predictions in a table
                        st.subheader("📋 All Face Predictions")
                        prediction_data = [
                            {"Frame": fname, "Fake Score": f"{fscore*100:.2f}%"}
                            for fname, fscore in sorted_faces
                        ]
                        st.dataframe(prediction_data, use_container_width=True)

        except Exception as e:
            st.error(f"❌ An error occurred: {str(e)}")
            import traceback
            st.error(traceback.format_exc())
