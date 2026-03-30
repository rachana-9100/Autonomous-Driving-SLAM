import cv2 as cv
import numpy as np
import os

# Source directory path
image_folder = 'C:/Users/racha/OneDrive - Saint Louis University/Desktop/Masters/AD/2011_09_26_drive_0001_sync/2011_09_26/2011_09_26_drive_0001_sync/image_02/data'

# Load the focal length and principal point information from the dataset
focal_length = 718.856
principal_point = (607.1928, 185.2157)

# List all files that are in the source directory
image_files = sorted([os.path.join(image_folder, f) for f in os.listdir(image_folder) if f.endswith('.png')])

# Define the keypoint_extraction function
def keypoint_extraction(camera_img1, camera_img2):
    # Create orb feature extractor
    camera_img1_orb1 = cv.ORB_create()  
    camera_img2_orb2 = cv.ORB_create()
    # Create a brute-force matcher
    key_point_matcher = cv.BFMatcher(cv.NORM_HAMMING, crossCheck=True)  

    key_point_1, des_1 = camera_img1_orb1.detectAndCompute(camera_img1, None)
    key_point_2, des_2 = camera_img2_orb2.detectAndCompute(camera_img2, None)
    # This method is for brute-force Matcher
    matches = key_point_matcher.match(des_1, des_2)  

    # sort the matches from min distance to max distance
    matches = sorted(matches, key=lambda x: x.distance)
    total_matches = np.size(matches)
    
    # set the minimum distance as the minimum distance we found between key points
    min_dist = matches[0].distance
    
    # set the maximum distance as the maximum distance we found between key points
    max_dist = matches[total_matches - 1].distance
    
    # set threshold to find good matches
    good_matches = []
    if min_dist < 30: 
        min_dist = 30

    for i in range(0, total_matches - 1):
        if matches[i].distance <= min_dist:
            good_matches.append(matches[i])

    # sort good matches
    good_matches = sorted(good_matches, key=lambda x: x.distance)
    
    # Get the matched key point coordinates for AV's movement estimation
    list_key_point_1 = []
    list_key_point_2 = []
    
    # We use 8 key points to calculate AV's movement
    # for good_match in good_matches[0:8]:
    for good_match in good_matches:   
        img1_idx = good_match.queryIdx
        img2_idx = good_match.trainIdx
        (x1, y1) = key_point_1[img1_idx].pt
        (x2, y2) = key_point_2[img2_idx].pt
        list_key_point_1.append((x1, y1))
        list_key_point_2.append((x2, y2))

    return list_key_point_1, list_key_point_2

# Iterate through the frames and extract the essential matrix, rotation matrix, and translation matrix
for i in range(0, len(image_files), 3):
    # Check if the next two frames are within the range of the list
    if i + 3 < len(image_files):
        # Get the frames
        camera_img1 = cv.imread(image_files[i])
        camera_img2 = cv.imread(image_files[i + 3])

        # Extract the keypoints and their coordinates
        kp_coord_1, kp_coord_2 = keypoint_extraction(camera_img1, camera_img2)
        kp_coord_1 = np.int32(kp_coord_1)
        kp_coord_2 = np.int32(kp_coord_2)

        # Calculate the essential matrix and the mask
        essential_matrix, mask = cv.findEssentialMat(kp_coord_1, kp_coord_2, focal_length, principal_point, cv.RANSAC)

        # Extract the rotation matrix and translation matrix
        points, Rotation, translation, mask = cv.recoverPose(essential_matrix, kp_coord_1, kp_coord_2, focal=focal_length, pp=principal_point)

         # Print the essential matrix, rotation matrix, and translation matrix
        print(f"Frame {i} to Frame {i + 3}:")
        print("Essential Matrix:")
        print(essential_matrix)
        print("Rotation Matrix:")
        print(Rotation)
        print("Translation Matrix:")
        print(translation)
        print()
    else:
        print(f"Skipping frames as they are out of range.")