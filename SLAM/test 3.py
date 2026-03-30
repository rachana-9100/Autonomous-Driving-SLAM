import numpy as np
import cv2
import os

dir_path = r'C:/Users/racha/OneDrive - Saint Louis University/Desktop/Masters/AD/FINAL PROJECT/SLAM/data'
dspath = r'C:/Users/racha/OneDrive - Saint Louis University/Desktop/Masters/AD/FINAL PROJECT/SLAM/matcingoutput'
files = os.listdir(dir_path)
query_img_bw = cv2.imread(os.path.join(dir_path, files[0]), cv2.IMREAD_GRAYSCALE)
file_count = 0

for image in files[1:]:
    file_count += 1
    if file_count % 2 == 0:
        continue

    train_img_path = os.path.join(dspath, image)
    print(f"Attempting to read: {train_img_path}")

    try:
        train_img_bw = cv2.imread(train_img_path, cv2.IMREAD_GRAYSCALE)
    except Exception as e:
        print(f"Error reading file {train_img_path}: {e}")
        continue

    # Initialize the ORB detector algorithm
    orb = cv2.ORB_create()

    # Now detect the keypoints and compute
    # the descriptors for the query image
    # and train image
    queryKeypoints, queryDescriptors = orb.detectAndCompute(query_img_bw, None)
    trainKeypoints, trainDescriptors = orb.detectAndCompute(train_img_bw, None)

    # Initialize the Matcher for matching
    # the keypoints and then match the
    # keypoints
    matcher = cv2.BFMatcher()
    matches = matcher.match(queryDescriptors, trainDescriptors)

    # draw the matches to the final image
    # containing both the images the drawMatches()
    # function takes both images and keypoints
    # and outputs the matched query image with
    # its train image
    matches = sorted(matches, key=lambda x: x.distance)
    final_img = cv2.drawMatches(query_img_bw, queryKeypoints, train_img_bw, trainKeypoints, matches[:20], None)
    final_img = cv2.resize(final_img, (1000, 650))

    # Show the final image
    cv2.imshow("Matches", final_img)
    cv2.waitKey(3000)

    query_img_bw = train_img_bw