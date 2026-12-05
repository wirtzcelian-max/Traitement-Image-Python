import cv2
import numpy
from Commun import morpho, strel

'''
def my_first_erode(image):
    #el_struct = strel.build('carre', 3, None) #gamma8
    im = image.copy()
    largeur = image.shape[1]
    hauteur = image.shape[0]
    for j in range(1, hauteur-1):
        for i in range(1, largeur-1):
            im[j, i] = min(image[j-1,i-1],image[j-1,i],image[j,i-1],image[j,i],image[j,i+1],image[j+1,i],image[j+1,i+1],image[j-1,i+1],image[j+1,i-1])

    return im

def my_first_dilate(image):
    #el_struct = strel.build('carre', 3, None) #gamma8
    im = image.copy()
    largeur = image.shape[1]
    hauteur = image.shape[0]
    for j in range(1, hauteur-1):
        for i in range(1, largeur-1):
            im[j, i] = max(image[j-1,i-1],image[j-1,i],image[j,i-1],image[j,i],image[j,i+1],image[j+1,i],image[j+1,i+1],image[j-1,i+1],image[j+1,i-1])

    return im

def  my_first_gradient(image):
    im1 = my_first_erode(image)
    im2 = my_first_dilate(image)
    largeur = image.shape[1]
    hauteur = image.shape[0]
    im3 = im2 - im1 #ATTENTION CA MARCHE JUSTE PARCE QUE ON A L'ORIGINE DANS GAMMA8 DONC PAS DE VALEUR NEGATIVE
    return im3
'''

'''
im1 = cv2.imread('Images/dog.png', cv2.IMREAD_GRAYSCALE)
im2 = my_first_gradient(im1)
cv2.imshow("Image", im2)
key = cv2.waitKey(0)
'''

def myerode(image, el):
    im = cv2.erode(image, el)
    return im

def mydilate(image, el):
    im = cv2.dilate(image, el[::-1,::-1])
    return im

def mygrad(image, el):
    return mydilate(image, el) - myerode(image, el)
    #ATTENTION SI L'ORIGINE EST PAS COMPRIS ON PEUT AVOIR DES VALEURS NEGATIVES


im = cv2.imread('Images/dog.png', cv2.IMREAD_GRAYSCALE)
el = strel.build('disque', 3, None)  # gamma8
im1 = myerode(im, el)
im2 = mydilate(im, el)
im3 = mygrad(im, el)
cv2.imshow("Image", im3)
key = cv2.waitKey(0)


'''
# Create a videocapture object
#IF YOU DONT HAVE A WEBCAM- Comment the next line and uncomment the one after
camera =cv2.VideoCapture(0)
#camera = cv2.VideoCapture('Images/SG1.m4v')
while (True):
    # get the current video frame
    return_code, image =camera.read()
    # Display the image
    cv2.imshow('Image', image)
    #Short pause to display the image, if the user presses the q button, exit
    r=cv2.waitKey(1)
    if r==ord('q'):
        break
# After the loop release the camera object
camera.release()
'''
