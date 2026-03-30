import cv2
import os

# Source directory path
image_folder = 'C:/Users/racha/OneDrive - Saint Louis University/Desktop/Masters/AD/FINAL PROJECT/SLAM/data'
output_folder = 'C:/Users/racha/OneDrive - Saint Louis University/Desktop/Masters/AD/FINAL PROJECT/SLAM/matchingoutput'


# Initialize ORB feature detector and descriptor
orb = cv2.ORB_create()

# Initialize Brute-Force matcher
bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)

# Get a list of all image filenames
image_filenames = [f for f in os.listdir(image_folder) if f.endswith('.png')]
image_filenames.sort()  # Sort the filenames to ensure proper order

# Iterate through consecutive pairs of frames
for i in range(len(image_filenames) - 1):
    # Read the current and next frame
    current_frame_path = os.path.join(image_folder, image_filenames[i])
    next_frame_path = os.path.join(image_folder, image_filenames[i + 1])
    current_frame = cv2.imread(current_frame_path)
    next_frame = cv2.imread(next_frame_path)

    # Detect ORB features and compute descriptors
    keypoints1, descriptors1 = orb.detectAndCompute(current_frame, None)
    keypoints2, descriptors2 = orb.detectAndCompute(next_frame, None)

    # Match features between the current and next frame
    matches = bf.match(descriptors1, descriptors2)

    # Sort matches by their distance
    matches = sorted(matches, key=lambda x: x.distance)

    # Draw top matches
    matched_image = cv2.drawMatches(current_frame, keypoints1, next_frame, keypoints2, matches[:50], None, flags=0)

    # Resize the matched image for display
    max_dimension = max(matched_image.shape[:2])
    scale = 1200 / max_dimension
    resized_matched_image = cv2.resize(matched_image, (0, 0), fx=scale, fy=scale)
    cv2.waitKey(500)

    # Save the matched image to the output folder
    output_filename = f"matched_{image_filenames[i]}_{image_filenames[i + 1]}.png"
    output_path = os.path.join(output_folder, output_filename)
    cv2.imwrite(output_path, matched_image)

    # Display the resized matched features
    cv2.imshow('Matched Features', resized_matched_image)
    cv2.waitKey(500)
    cv2.destroyAllWindows()