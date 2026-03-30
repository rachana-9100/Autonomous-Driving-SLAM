import sys
import os
from pathlib import Path
import cv2

path = str(Path(Path(__file__).parent.absolute()).parent.absolute())
sys.path.insert(0, path)
from matplotlib.pyplot import imshow
from Include.header import grayscaleimage

class CovertToGrayscale(grayscaleimage):
    def covert_to_greyscale(self, img):
        gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        return gray_img

    def show_result(self, img):
        imshow(img)
        cv2.waitKey(500)

def main():
    obj = CovertToGrayscale()
    #images path
    img_path = 'C:/Users/racha/OneDrive - Saint Louis University/Desktop/Masters/AD/FINAL PROJECT/residential dataset/2011_09_26/2011_09_26_drive_0020_sync/image_00/data'
    output_path = 'C:/Users/racha/OneDrive - Saint Louis University/Desktop/Masters/AD/FINAL PROJECT/data/grey_images'

    files = os.listdir(img_path)
    for images in files:
        img = cv2.imread(os.path.join(img_path, images))
        print(img)
        gray_img = obj.covert_to_greyscale(img)  
         # Save the grayscale image
        cv2.imwrite(os.path.join(output_path, images), gray_img)
         # Display the grayscale image
        cv2.imshow(images, gray_img) 
        obj.show_result(gray_img)

if __name__ == "__main__":
    main()