import cv2
import sys
import os

def initialize_models():
    """
    Load pre-trained Haar Cascade classifiers (ML models)
    These are trained on thousands of positive/negative samples
    """
    try:
        # Face detection model - trained to recognize facial features
        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        
        # Smile detection model - trained to recognize smile patterns
        smile_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_smile.xml'
        )
        
        # Verify models loaded successfully
        if face_cascade.empty() or smile_cascade.empty():
            raise IOError("Failed to load Haar Cascade models")
            
        return face_cascade, smile_cascade
    
    except Exception as e:
        print(f"Error loading models: {e}")
        sys.exit(1)

def detect_faces_and_smiles(frame, face_cascade, smile_cascade):
    """
    Apply ML models to detect faces and smiles in the frame
    
    AI/ML Concepts:
    - Feature extraction: Converting image to grayscale enhances edge detection
    - Multi-scale detection: detectMultiScale searches at different scales
    - Region of Interest (ROI): Smile detection only within face region (optimization)
    """
    # Convert to grayscale - reduces computational complexity and improves detection
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Face Detection Parameters:
    # scaleFactor: Image pyramid scale reduction (1.3 = 30% reduction per scale)
    # minNeighbors: Quality threshold - higher = fewer false positives
    # minSize: Minimum face size to detect (performance optimization)
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5,
        minSize=(30, 30)
    )
    
    results = []
    
    for (x, y, w, h) in faces:
        # Extract Region of Interest (ROI) - the face area
        # This is a key optimization: only search for smiles within detected faces
        roi_gray = gray[y:y+h, x:x+w]
        
        # Smile Detection within face ROI
        # More sensitive parameters for smile detection
        smiles = smile_cascade.detectMultiScale(
            roi_gray,
            scaleFactor=1.8,
            minNeighbors=20,
            minSize=(25, 25)
        )
        
        # Store detection results
        results.append({
            'face': (x, y, w, h),
            'smiling': len(smiles) > 0
        })
    
    return results

def draw_annotations(frame, detections):
    """
    Provide visual feedback for detected faces and smiles
    """
    for detection in detections:
        x, y, w, h = detection['face']
        
        # Draw green bounding box around face
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        
        # Add "Smiling" label if smile detected
        if detection['smiling']:
            cv2.putText(
                frame,
                'Smiling',
                (x, y-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0, 255, 0),
                2
            )
    
    return frame

def process_image(image_path, face_cascade, smile_cascade, output_path):
    """
    Process a single image for smile detection
    """
    # Read the image
    frame = cv2.imread(image_path)
    
    if frame is None:
        print(f"Error: Could not read image {image_path}")
        return None
    
    # Apply detection
    detections = detect_faces_and_smiles(frame, face_cascade, smile_cascade)
    
    # Add annotations
    annotated_frame = draw_annotations(frame, detections)
    
    # Save the result
    cv2.imwrite(output_path, annotated_frame)
    
    return detections

def main():
    """
    Main execution for processing dataset images
    """
    print("Initializing Smile Detection System...")
    
    # Load pre-trained ML models
    face_cascade, smile_cascade = initialize_models()
    
    # Create directories
    os.makedirs('dataset', exist_ok=True)
    os.makedirs('results', exist_ok=True)
    
    print("System ready! Processing dataset images...")
    
    # Process all images in dataset folder
    image_files = [f for f in os.listdir('dataset') if f.endswith(('.jpg', '.jpeg', '.png'))]
    
    if not image_files:
        print("No images found in dataset folder. Please add images to 'dataset/' directory.")
        return
    
    total_faces = 0
    total_smiles = 0
    
    for img_file in image_files:
        input_path = os.path.join('dataset', img_file)
        output_path = os.path.join('results', f'detected_{img_file}')
        
        print(f"\nProcessing: {img_file}")
        detections = process_image(input_path, face_cascade, smile_cascade, output_path)
        
        if detections:
            faces = len(detections)
            smiles = sum(1 for d in detections if d['smiling'])
            total_faces += faces
            total_smiles += smiles
            
            print(f"  - Faces detected: {faces}")
            print(f"  - Smiles detected: {smiles}")
            print(f"  - Result saved to: {output_path}")
    
    print("\n" + "="*50)
    print("SUMMARY RESULTS:")
    print("="*50)
    print(f"Total images processed: {len(image_files)}")
    print(f"Total faces detected: {total_faces}")
    print(f"Total smiles detected: {total_smiles}")
    print(f"Smile rate: {(total_smiles/total_faces*100) if total_faces > 0 else 0:.1f}%")
    print("="*50)

if __name__ == "__main__":
    main()