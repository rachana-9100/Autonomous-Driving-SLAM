import numpy as np
import cv2 as cv
from matplotlib import pyplot as plt
import os

path = r'C:/Users/usama/OneDrive/Desktop/data'
dspath = r'C:/Users/usama/OneDrive/Desktop/SLAM/New folder (2)'
files = os.listdir(path)

for image in files:

                img = cv.imread(os.path.join(path,image), cv.IMREAD_GRAYSCALE)
                # Initiate ORB detector
                orb = cv.ORB_create(nfeatures= 2000)
                # find the keypoints with ORB
                kp = orb.detect(img,None)
                # compute the descriptors with ORB
                kp, des = orb.compute(img, kp)
                # draw only keypoints location,not size and orientation
                img2 = cv.drawKeypoints(img, kp, None, color=(0,255,0), flags=0)
                cv.imwrite(os.path.join(dspath,image), img2)
                cv.imshow(os.path.join(dspath,image), img2),
                plt.show()



 
                
