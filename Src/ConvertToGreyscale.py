import sys
import os
from pathlib import Path
path = str(Path(Path(__file__).parent.absolute()).parent.absolute())
sys.path.insert(0, path)

from imageio import imwrite
from matplotlib.pyplot import imshow
from Include.header import grayscaleimage
import os, cv2


class CovertToGrayscale(grayscaleimage):

         
   def covert_to_greyscale (img):
       
        gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        return gray_img  

 
   def show_result(img):
       imshow(img)
       cv2.waitKey(1000)
    
   
def main():
     
    obj = CovertToGrayscale
    img_path = r'C:/Users/usama/OneDrive/Desktop/AD-project/Data/data'   
    output_path = r'C:/Users/usama/OneDrive/Desktop/AD-project/Data/gray_images'

    files = os.listdir(img_path)
    
    for images in files:
     img = cv2.imread(os.path.join(img_path,images))
     print(img)
     gray_img= obj.covert_to_greyscale(img)
 #    cv2.imwrite(os.path.join(output_path, images),gray_img)
     cv2.imshow(os.path.join(output_path, images),gray_img)
     obj.show_result(gray_img)

if __name__ == "__main__":
    main()
