import cv2
import os

# Source directory path
image_folder = 'C:/Users/racha/OneDrive - Saint Louis University/Desktop/Masters/AD/2011_09_26_drive_0001_sync/2011_09_26/2011_09_26_drive_0001_sync/image_02/data'

# Initialize ORB feature detector and descriptor with a maximum of 1000 keypoints
orb = cv2.ORB_create(nfeatures=1000)

# Iterate through all images in the folder
for filename in os.listdir(image_folder):
    if filename.endswith('.png'):
        # Read the image
        image_path = os.path.join(image_folder, filename)
        image = cv2.imread(image_path)

        # Find the keypoints with ORB
        keypoints = orb.detect(image, None)

        # Compute the descriptors with ORB
        keypoints, descriptors = orb.compute(image, keypoints)

        # Draw keypoints on the image (optional, for visualization)
        image_with_keypoints = cv2.drawKeypoints(image, keypoints, None, color=(0, 255, 0), flags=0)

        # Print the number of keypoints detected
        print(f"Number of keypoints detected: {len(keypoints)}")

        # Display the image with keypoints (optional, for visualization)
        cv2.imshow('ORB Features', image_with_keypoints)
        cv2.waitKey(0)
        cv2.destroyAllWindows()