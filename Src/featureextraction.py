import sys
import os
from pathlib import Path
import numpy as np
import cv2 as cv
from matplotlib import pyplot as plt

path = str(Path(Path(__file__).parent.absolute()).parent.absolute())
sys.path.insert(0, path)
from Include.header import SLAM_system

class SLAM(SLAM_system):
    def read_frame():
        #images path
        path = 'C:/Users/racha/OneDrive - Saint Louis University/Desktop/Masters/AD/FINAL PROJECT/data/grey_images'
        files = os.listdir(path)
        for image in files:
            img = cv.imread(os.path.join(path, image))
        return img

    def fast_feature():
        #images path
        dspath = 'C:/Users/racha/OneDrive - Saint Louis University/Desktop/Masters/AD/FINAL PROJECT/data/featureimages'
        path = 'C:/Users/racha/OneDrive - Saint Louis University/Desktop/Masters/AD/FINAL PROJECT/data/grey_images'
        files = os.listdir(path)
        for image in files:
            img = cv.imread(os.path.join(path, image))
            fast = cv.FastFeatureDetector_create()
            # find and draw the keypoints
            kp = fast.detect(img)
            print()
            img2 = cv.drawKeypoints(img, kp, None, color=(255, 0, 0))
            # Print all default params
            print("Threshold: {}".format(fast.getThreshold()))
            print("nonmaxSuppression:{}".format(fast.getNonmaxSuppression()))
            print("neighborhood: {}".format(fast.getType()))
            print("Total Keypoints with nonmaxSuppression: {}".format(len(kp)))
            print(img)
            cv.imwrite(os.path.join(dspath, image), img2)
            # Disable nonmaxSuppression
            fast.setNonmaxSuppression(0)
            kp = fast.detect(img, None)
            print("Total Keypoints without nonmaxSuppression: {}".format(len(kp)))
            img3 = cv.drawKeypoints(img, kp, None, color=(255, 0, 0))
            cv.imwrite('output1.png', img3)
            cv.imshow('output1.png', img2)
            cv.imshow(os.path.join(dspath, image), img2)
            cv.waitKey(5)

    def ORB_feature_extration():
        kf_path = 'C:/Users/racha/OneDrive - Saint Louis University/Desktop/Masters/AD/FINAL PROJECT/data/keyframes'
        dspath = 'C:/Users/racha/OneDrive - Saint Louis University/Desktop/Masters/AD/FINAL PROJECT/data/orbimages'
        path = 'C:/Users/racha/OneDrive - Saint Louis University/Desktop/Masters/AD/FINAL PROJECT/data/grey_images'
        files = os.listdir(path)
        file_count = 0
        # Store a keyframe every 10 frames
        keyframe_interval = 10  
        for image in files:
            img = cv.imread(os.path.join(path, image))
            orb = cv.ORB_create(nfeatures=7000)
            kp = orb.detect(img, None)
            kp, des = orb.compute(img, kp)
            img2 = cv.drawKeypoints(img, kp, None, color=(0, 255, 0), flags=0)
            cv.imwrite(os.path.join(dspath, image), img2)
            cv.imshow(os.path.join(dspath, image), img2)
            print(len(kp))

            # Store a keyframe every 'keyframe_interval' frames
            if file_count % keyframe_interval == 0:
                cv.imwrite(os.path.join(kf_path, image), img)

            file_count += 1
            plt.show()

        return img2, kp, des

    def Mapping():
        kf_path = 'C:/Users/racha/OneDrive - Saint Louis University/Desktop/Masters/AD/FINAL PROJECT/data/keyframes'
        files = os.listdir(kf_path)

        query_img_bw = cv.imread(os.path.join(kf_path, files[0]))

        for image in files[0:]:
            train_img_bw = cv.imread(os.path.join(kf_path, image))

            # Initialize the ORB detector algorithm
            orb = cv.ORB_create()

            queryKeypoints, queryDescriptors = orb.detectAndCompute(query_img_bw, None)
            trainKeypoints, trainDescriptors = orb.detectAndCompute(train_img_bw, None)

            matcher = cv.BFMatcher()
            matches = matcher.match(queryDescriptors, trainDescriptors)
            matches = sorted(matches, key=lambda x: x.distance)

            final_img = cv.drawMatches(query_img_bw, queryKeypoints,
                                       train_img_bw, trainKeypoints, matches[:30], None)

            final_img = cv.resize(final_img, (1000, 650))

            # Show the final image
            cv.imshow("Matches", final_img)

            cv.waitKey(300)

            src_pts = np.float32([queryKeypoints[m.queryIdx].pt for m in matches]).reshape(-1, 1, 2)
            dst_pts = np.float32([trainKeypoints[m.trainIdx].pt for m in matches]).reshape(-1, 1, 2)
             #fundamental matrix
            [F, mask] = cv.findFundamentalMat(src_pts, dst_pts, cv.FM_RANSAC)
            print('------------------')
            print("Fundamental Matrix")

            print(F)
            print("===========================")
             #essential matrix
            E, mask = cv.findEssentialMat(src_pts, dst_pts, focal=1.0, pp=(0., 0.),
                                          method=cv.RANSAC, prob=0.999)

            print('------------------')
            print("Essential Matrix")
            print(E)
            print("===========================")
              #rotation matrix
            _, R, t, _ = cv.recoverPose(E, src_pts, dst_pts, focal=1.0, pp=(0., 0.))
            print('------------------')
            print("Rotation matrix")

            print(R)
            print("===========================")

            print('------------------')
            print("translation ")

            print(t)
            print("===========================")

            query_img_bw = train_img_bw

        return R, t

    def driving_tracjectory(R, t):
        # compute the cumulative translation
        camera_positions = []
        cum_trans = np.cumsum(t, axis=0)

        # compute the cumulative rotation
        cum_rot = np.zeros_like(R)
        camera_positions.append(cum_rot)
        for i in range(len(R)):
            cum_rot = R.dot(cum_rot) + t + i
            camera_positions.append(cum_rot)

        # plot the driving trajectory
        plots = np.array(camera_positions).T
        fig = plt.figure()
        ax = fig.add_subplot()
        ax.plot(plots[0][1], plots[0][2], '-b')
        ax.set_xlabel('X')
        ax.set_ylabel('Y')

        plt.show()

        return True

def main():
    obj = SLAM

    obj.fast_feature()
    obj.ORB_feature_extration()
    R, T = obj.Mapping()
    value = obj.driving_tracjectory(R, T)
    print(value)
    print(R)

if __name__ == "__main__":
    main()