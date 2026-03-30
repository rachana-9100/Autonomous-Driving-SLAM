import cv2
import os

# Source directory path
image_folder = 'C:/Users/racha/OneDrive - Saint Louis University/Desktop/Masters/AD/FINAL PROJECT/residential dataset/2011_09_26/2011_09_26_drive_0020_sync/image_00/data'

# Initialize FAST feature detector
fast = cv2.FastFeatureDetector_create()

# List all files that are in the source directory
image_filenames = [f for f in os.listdir(image_folder) if f.endswith('.png')]

# Iterate through all images in the folder
for filename in image_filenames:
    # Read the image
    image_path = os.path.join(image_folder, filename)
    image = cv2.imread(image_path)

    # Detect FAST features with non-maximum suppression
    keypoints_with_nms = fast.detect(image, None)

    # Print default parameters
    print("Threshold: {}".format(fast.getThreshold()))
    print("nonmaxSuppression: {}".format(fast.getNonmaxSuppression()))
    print("neighborhood: {}".format(fast.getType()))
    print("Total Keypoints with nonmaxSuppression: {}".format(len(keypoints_with_nms)))

    # Draw keypoints with non-maximum suppression
    image_with_keypoints_nms = cv2.drawKeypoints(image, keypoints_with_nms, None, color=(255, 0, 0))

    # Disable non-maximum suppression
    fast.setNonmaxSuppression(0)
    keypoints_without_nms = fast.detect(image, None)
    print("Total Keypoints without nonmaxSuppression: {}".format(len(keypoints_without_nms)))

    # Draw keypoints without non-maximum suppression
    image_with_keypoints_no_nms = cv2.drawKeypoints(image, keypoints_without_nms, None, color=(255, 0, 0))

    # Display the images with keypoints
    cv2.imshow('FAST Features with NMS', image_with_keypoints_nms)
    cv2.imshow('FAST Features without NMS', image_with_keypoints_no_nms)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    # Re-enable non-maximum suppression for the next iteration
    fast.setNonmaxSuppression(1)