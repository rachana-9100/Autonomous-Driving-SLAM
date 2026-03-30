import cv2 as cv
import numpy as np
import os
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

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
    camera_img1_orb = cv.ORB_create()  
    camera_img2_orb = cv.ORB_create()
    # Create a brute-force matcher
    key_point_matcher = cv.BFMatcher(cv.NORM_HAMMING, crossCheck=True)  

    key_point_1, des_1 = camera_img1_orb.detectAndCompute(camera_img1, None)
    key_point_2, des_2 = camera_img2_orb.detectAndCompute(camera_img2, None)

    # This method is for brute-force Matcher
    matches = key_point_matcher.match(des_1, des_2) 

    # Filter good matches
    good_matches = [m for m in matches if m.distance < 30] 

    # Get the matched key point coordinates for AV's movement estimation
    list_key_point_1 = np.float32([key_point_1[m.queryIdx].pt for m in good_matches])
    list_key_point_2 = np.float32([key_point_2[m.trainIdx].pt for m in good_matches])

    return list_key_point_1, list_key_point_2

# Initialize the camera position as the origin
camera_positions = [(0, 0, 0)]

# Initialize lists to store trajectory points for different frame skips
trajectory_every_frame = []
trajectory_every_three_frames = []
trajectory_every_five_frames = []

# Iterate through the frames and extract the essential matrix, rotation matrix, and translation matrix
for i in range(len(image_files) - 1):
    # Get the frames
    camera_img1 = cv.imread(image_files[i])
    camera_img2 = cv.imread(image_files[i + 1])

    # Extract the keypoints and their coordinates
    kp_coord_1, kp_coord_2 = keypoint_extraction(camera_img1, camera_img2)

    # Calculate the essential matrix and the mask
    essential_matrix, mask = cv.findEssentialMat(kp_coord_1, kp_coord_2, focal_length, principal_point, cv.RANSAC)

    # Extract the rotation matrix and translation vector
    _, R, t, _ = cv.recoverPose(essential_matrix, kp_coord_1, kp_coord_2, focal=focal_length, pp=principal_point)

    # Update the camera position using the current rotation and translation
    current_position = np.array(camera_positions[-1]).reshape(-1, 1)
    new_position = current_position + np.dot(R, t)
    camera_positions.append(new_position.flatten())

    # Store trajectory points for every frame
    trajectory_every_frame.append(new_position.flatten())

    # Store trajectory points for every three frames
    if i % 3 == 0:
        trajectory_every_three_frames.append(new_position.flatten())

    # Store trajectory points for every five frames
    if i % 5 == 0:
        trajectory_every_five_frames.append(new_position.flatten())

# Convert trajectory lists to numpy arrays
trajectory_every_frame = np.array(trajectory_every_frame)
trajectory_every_three_frames = np.array(trajectory_every_three_frames)
trajectory_every_five_frames = np.array(trajectory_every_five_frames)

# Plot the trajectories in separate 3D graphs
fig = plt.figure(figsize=(15, 15))

# Plot trajectory considering every frame
ax1 = fig.add_subplot(311, projection='3d')
ax1.plot(trajectory_every_frame[:, 0], trajectory_every_frame[:, 1], trajectory_every_frame[:, 2])
ax1.set_xlabel('X')
ax1.set_ylabel('Y')
ax1.set_zlabel('Z')
ax1.set_title('Trajectory considering every frame')

# Plot trajectory considering every three frames
ax2 = fig.add_subplot(312, projection='3d')
ax2.plot(trajectory_every_three_frames[:, 0], trajectory_every_three_frames[:, 1], trajectory_every_three_frames[:, 2])
ax2.set_xlabel('X')
ax2.set_ylabel('Y')
ax2.set_zlabel('Z')
ax2.set_title('Trajectory considering every three frames')

# Plot trajectory considering every five frames
ax3 = fig.add_subplot(313, projection='3d')
ax3.plot(trajectory_every_five_frames[:, 0], trajectory_every_five_frames[:, 1], trajectory_every_five_frames[:, 2])
ax3.set_xlabel('X')
ax3.set_ylabel('Y')
ax3.set_zlabel('Z')
ax3.set_title('Trajectory considering every five frames')

plt.tight_layout()
plt.show()
