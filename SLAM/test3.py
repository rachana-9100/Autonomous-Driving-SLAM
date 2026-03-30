# import cv2

# # Read the frames
# frame1 = cv2.imread('C:/Users/usama/OneDrive/Desktop/data/0.png')
# frame2 = cv2.imread('C:/Users/usama/OneDrive/Desktop/data/1.png')

# # Create a SIFT object
# sift = cv2.SIFT_create()

# # Detect and compute keypoints and descriptors in the frames
# kp1, des1 = sift.detectAndCompute(frame1, None)
# kp2, des2 = sift.detectAndCompute(frame2, None)

# # Create a BFMatcher object and match the descriptors
# bf = cv2.BFMatcher()
# matches = bf.match(des1, des2)

# # Sort the matches by distance
# matches = sorted(matches, key = lambda x:x.distance)

# # Draw the first 10 matches
# result = cv2.drawMatches(frame1, kp1, frame2, kp2, matches[:10], None, flags=2)

# # Show the result
# cv2.imshow('Matches', result)
# cv2.waitKey(5000)



import numpy as np
import cv2
import os
 

dir_path = r'C:/Users/usama/OneDrive/Desktop/SLAM/data'
dspath = r'C:/Users/usama/OneDrive/Desktop/SLAM/New folder (2)'
files = os.listdir(dir_path)

query_img_bw = cv2.imread(os.path.join(dir_path,files[0]),cv2.IMREAD_GRAYSCALE)
file_count = 0
for image in files[1:]:
    file_count += 1
    if file_count % 2 == 0:
        continue   
    print(image)      
    train_img_bw = cv2.imread(os.path.join(dspath,image), cv2.IMREAD_GRAYSCALE)   
   
    # Initialize the ORB detector algorithm
    orb = cv2.ORB_create()
   
    # Now detect the keypoints and compute
    # the descriptors for the query image
    # and train image
    queryKeypoints, queryDescriptors = orb.detectAndCompute(query_img_bw,None)
    trainKeypoints, trainDescriptors = orb.detectAndCompute(train_img_bw,None)
  
    # Initialize the Matcher for matching
    # the keypoints and then match the
    # keypoints
    matcher = cv2.BFMatcher()
    matches = matcher.match(queryDescriptors,trainDescriptors)
   
    # draw the matches to the final image
    # containing both the images the drawMatches()
    # function takes both images and keypoints
    # and outputs the matched query image with
    # its train image
    matches = sorted(matches, key = lambda x:x.distance)
    
    
    final_img = cv2.drawMatches(query_img_bw, queryKeypoints, 
    train_img_bw, trainKeypoints, matches[:20],None)
   
    final_img = cv2.resize(final_img, (1000,650))
  
    # Show the final image
    cv2.imshow("Matches", final_img)
    cv2.waitKey(3000)

    query_img_bw = train_img_bw
