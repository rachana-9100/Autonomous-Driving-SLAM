import os
import cv2

# Source directory path
image_folder = 'C:/Users/racha/OneDrive - Saint Louis University/Desktop/Masters/AD/2011_09_26_drive_0001_sync/2011_09_26/2011_09_26_drive_0001_sync/image_02/data' 

# List all files that are in the source directory
list = os.listdir(image_folder)

# Iterate through each image in the directory
for image in list:

    # Read the image
    img = cv2.imread(os.path.join(image_folder,image))
    
    # Convert the image to grayscale
    gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    
    # Display the grayscale image
    cv2.imshow(os.path.join(image),gray)
    cv2.imshow('Grayscale', gray)

    
    # Wait for 100 milliseconds
    cv2.waitKey(100)
    
    # Print the grayscale matrix
    print(gray)

# Close all OpenCV windows
cv2.destroyAllWindows()
