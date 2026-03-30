import numpy as np
import cv2 as cv
from matplotlib import pyplot as plt
import os
# Source directory path
path = r'C:/Users/racha/OneDrive - Saint Louis University/Desktop/Masters/AD/FINAL PROJECT/residential dataset/2011_09_26/2011_09_26_drive_0020_sync/image_00/data'
#output folder path
dspath = r'C:/Users/racha/OneDrive - Saint Louis University/Desktop/Masters/AD/FINAL PROJECT/SLAM/slamoutput'
#for all images in folder
files = os.listdir(path)

for image in files:
                img = cv.imread(os.path.join(path,image), cv.IMREAD_GRAYSCALE) # `<opencv_root>/samples/data/blox.jpg`
                # Initiate FAST object with default values
                fast = cv.FastFeatureDetector_create()
                # find and draw the keypointss
                kp = fast.detect(img,None)
                fast.setThreshold(20)
                img2 = cv.drawKeypoints(img, kp, None, color=(255,0,0))
                # Print all default params
                print( "Threshold: {}".format(fast.getThreshold()) )
                print( "nonmaxSuppression:{}".format(fast.getNonmaxSuppression()) )
                print( "neighborhood: {}".format(fast.getType()) )
                print( "Total Keypoints with nonmaxSuppression: {}".format(len(kp)) )
                cv.imwrite(os.path.join(dspath,image), img2)
                # Disable nonmaxSuppression
                fast.setNonmaxSuppression(0)
                kp = fast.detect(img, None)
                print( "Total Keypoints without nonmaxSuppression: {}".format(len(kp)) )
                img3 = cv.drawKeypoints(img, kp, None, color=(255,0,0))
                cv.imwrite(os.path.join(dspath,image), img3)
                cv.imshow(os.path.join(dspath,image), img3)
                cv.waitKey(5)