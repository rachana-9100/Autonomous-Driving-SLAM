import numpy as np
import cv2
import os
   
      
# Read the query image as query_img
# and train image This query image
# is what you need to find in train image
# Save it in the same directory
# with the name image.jpg  


dir_path = r'C:/Users/usama/OneDrive/Desktop/SLAM/data'
dspath = r'C:/Users/usama/OneDrive/Desktop/SLAM/New folder (2)'
files = os.listdir(dir_path)

query_img_bw = cv2.imread(os.path.join(dir_path,files[0]),cv2.IMREAD_GRAYSCALE)
file_count = 0
for image in files[1:]:
    file_count += 1
    if file_count % 2 == 0:
        continue                   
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
   
    src_pts = np.float32([ queryKeypoints[m.queryIdx].pt for m in matches ]).reshape(-1,1,2)
    dst_pts = np.float32([ trainKeypoints[m.trainIdx].pt for m in matches ]).reshape(-1,1,2)

    [F, mask] = cv2.findFundamentalMat(src_pts,dst_pts,cv2.FM_RANSAC)

    print("Fundamental Matrix")
    print(F)

    E, mask = cv2.findEssentialMat(src_pts, dst_pts, focal=1.0, pp=(0., 0.),
                                       method=cv2.RANSAC, prob=0.999)
    
    print("Essential Matrix")
    print(E)

    _, R, t, _ = cv2.recoverPose(E,src_pts, dst_pts, focal=1.0, pp=(0., 0.) )


    print("Rotation matrix")

    print(R)

    print("translation ")

    print(t)
    print('===============================================')
    
    query_img_bw = train_img_bw
   



    # containing both the images the drawMatches()
    # function takes both images and keypoints
    # and outputs the matched query image with
    # its train image

    final_img = cv2.drawMatches(query_img_bw, queryKeypoints, 
    train_img_bw, trainKeypoints, matches[:20],None)
   
    final_img = cv2.resize(final_img, (1000,650))
  
    

    query_img_bw = train_img_bw

