import cv2
import urllib.request
import os

def download_sample_images():
    """
    Download sample face images from OpenCV's GitHub repository
    """
    # Real sample images from OpenCV repository
    samples = [
        {
            'url': 'https://raw.githubusercontent.com/opencv/opencv/master/samples/data/lena.jpg',
            'name': 'sample1.jpg'
        },
        {
            'url': 'https://raw.githubusercontent.com/opencv/opencv/4.x/samples/data/lena.jpg',
            'name': 'sample2.jpg'
        }
    ]
    
    os.makedirs('dataset', exist_ok=True)
    
    print("Downloading real face images...")
    print("="*50)
    
    for sample in samples:
        try:
            output_path = os.path.join('dataset', sample['name'])
            print(f"Downloading {sample['name']}...")
            urllib.request.urlretrieve(sample['url'], output_path)
            print(f"✓ Saved to: {output_path}")
        except Exception as e:
            print(f"✗ Failed to download {sample['name']}: {e}")
    
    print("="*50)

def create_variations():
    """
    Create variations of downloaded images for testing
    """
    print("\nCreating image variations...")
    
    # Check if we have any downloaded images
    dataset_files = [f for f in os.listdir('dataset') if f.endswith('.jpg')]
    
    if not dataset_files:
        print("No images found to create variations")
        return
    
    for img_file in dataset_files:
        img_path = os.path.join('dataset', img_file)
        img = cv2.imread(img_path)
        
        if img is not None:
            # Create a flipped version
            flipped = cv2.flip(img, 1)
            flipped_path = os.path.join('dataset', f'flipped_{img_file}')
            cv2.imwrite(flipped_path, flipped)
            print(f"✓ Created: {flipped_path}")
            
            # Create a slightly rotated version
            height, width = img.shape[:2]
            center = (width // 2, height // 2)
            rotation_matrix = cv2.getRotationMatrix2D(center, 5, 1.0)
            rotated = cv2.warpAffine(img, rotation_matrix, (width, height))
            rotated_path = os.path.join('dataset', f'rotated_{img_file}')
            cv2.imwrite(rotated_path, rotated)
            print(f"✓ Created: {rotated_path}")

if __name__ == "__main__":
    download_sample_images()
    create_variations()
    
    # Count total images
    total = len([f for f in os.listdir('dataset') if f.endswith('.jpg')])
    print(f"\nTotal images in dataset: {total}")