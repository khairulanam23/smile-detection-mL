import cv2
import numpy as np
import os

def create_sample_face_image(filename, has_smile=False):
    """
    Create a synthetic face image for testing
    """
    # Create a blank image (white background)
    img = np.ones((400, 400, 3), dtype=np.uint8) * 255
    
    # Draw face (circle)
    cv2.circle(img, (200, 200), 120, (200, 180, 150), -1)
    
    # Draw eyes
    cv2.circle(img, (160, 170), 15, (50, 50, 50), -1)  # Left eye
    cv2.circle(img, (240, 170), 15, (50, 50, 50), -1)  # Right eye
    
    # Draw nose
    cv2.ellipse(img, (200, 210), (10, 15), 0, 0, 180, (150, 120, 100), -1)
    
    # Draw mouth
    if has_smile:
        # Smiling mouth (arc upward)
        cv2.ellipse(img, (200, 250), (50, 30), 0, 0, 180, (100, 50, 50), 3)
        cv2.ellipse(img, (200, 250), (50, 25), 0, 0, 180, (255, 200, 200), -1)
    else:
        # Neutral mouth (straight line)
        cv2.line(img, (160, 260), (240, 260), (100, 50, 50), 3)
    
    # Add some texture/noise for realism
    noise = np.random.randint(-20, 20, img.shape, dtype=np.int16)
    img = np.clip(img.astype(np.int16) + noise, 0, 255).astype(np.uint8)
    
    # Save the image
    cv2.imwrite(filename, img)
    print(f"Created: {filename}")

def download_real_sample_images():
    """
    Download some real sample images from a public dataset
    """
    import urllib.request
    
    # Sample images from public sources (these are placeholder URLs)
    # In a real scenario, you'd use actual face datasets
    sample_urls = [
        # These are example URLs - they may not work, but demonstrate the concept
        "https://raw.githubusercontent.com/opencv/opencv/master/samples/data/lena.jpg",
    ]
    
    for i, url in enumerate(sample_urls):
        try:
            output_path = f"dataset/sample_real_{i+1}.jpg"
            urllib.request.urlretrieve(url, output_path)
            print(f"Downloaded: {output_path}")
        except Exception as e:
            print(f"Could not download {url}: {e}")

def main():
    os.makedirs('dataset', exist_ok=True)
    
    print("Creating synthetic test dataset...")
    print("="*50)
    
    # Create synthetic images with and without smiles
    create_sample_face_image('dataset/person1_smiling.jpg', has_smile=True)
    create_sample_face_image('dataset/person2_neutral.jpg', has_smile=False)
    create_sample_face_image('dataset/person3_smiling.jpg', has_smile=True)
    create_sample_face_image('dataset/person4_neutral.jpg', has_smile=False)
    create_sample_face_image('dataset/person5_smiling.jpg', has_smile=True)
    
    print("="*50)
    print("Dataset created successfully!")
    print(f"Total images: 5")
    print("Location: dataset/")

if __name__ == "__main__":
    main()