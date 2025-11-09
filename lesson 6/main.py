import cv2
import os
from PIL import Image
os.chdir("C:/Users/anind/OneDrive/Desktop/Python/Open cv/lesson 6/images")
path = "C:/Users/anind/OneDrive/Desktop/Python/Open cv/lesson 6/images"
mean_height = 0
mean_width = 0
number_of_images = len(os.listdir('.'))
for file in os.listdir('.'):
    img = Image.open(os.path.join(path,file))
    width,height = img.size
    mean_width = mean_width+width
    mean_height = mean_height + height
mean_width = mean_width//number_of_images
mean_height = mean_height//number_of_images
print(mean_width)
print(mean_height)
