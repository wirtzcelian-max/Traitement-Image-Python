import cv2
import numpy
import sys
from Commun import morpho, strel, myutil


def riz(nom_image, r, s):
    '''
    Question 2 / Question 3 :
    On utilise Tophat pour les premières images ou bottomhat pour la dernière.
    '''

    """
    im = cv2.imread('Images/text.png', cv2.IMREAD_GRAYSCALE)
    
    l = strel.build('disque', 3)
    im2 = im - morpho.myopen(im, l)
    #s = myutil.myseuil_interactif(im2)
    #im_bin = myutil.seuil(im2,s)
    im3 = myutil.seuil(im2, 2)
    cv2.imshow("Image", im3)
    key = cv2.waitKey(0)
    """

    ''' Question 5 : '''

    """
    im = cv2.imread('Images/text4.png', cv2.IMREAD_GRAYSCALE)

    l = strel.build('disque', 3)
    im2 = morpho.myclose(im, l) - im
    #s = myutil.myseuil_interactif(im2)
    #im_bin = myutil.seuil(im2,s)
    im3 = myutil.seuil(im2, 2)
    cv2.imshow("Image", im3)
    key = cv2.waitKey(0)
    """

    #im = cv2.imread('Images/rice.png', cv2.IMREAD_GRAYSCALE)
    im = cv2.imread(nom_image, cv2.IMREAD_GRAYSCALE)

    ''' Question 1 : '''

    l = strel.build('disque', r)
    im2 = im - morpho.myopen(im, l)
    #s = myutil.myseuil_interactif(im2)
    #im_bin = myutil.seuil(im2,s)
    im3 = myutil.seuil(im2, s)
    """
    cv2.imshow("Image", im3)
    key = cv2.waitKey(0)
    """

    ''' Question 2 : '''
    var = 1
    l = strel.build('disque', var)
    im4 = morpho.myerode(im3, l)

    while(numpy.sum(im4) != 0):
        var = var + 0.1
        l = strel.build('disque', var)
        im4 = morpho.myerode(im3, l)
        #cv2.imshow("Image", im4)
        #key = cv2.waitKey(0)
        #print(round(var*2 - 1, 5))
    ''' Question 3 : cela n'est pas satisfaisant car le bord est considéré comme tout blanc puisqu'on utilise myerode. Donc je vais travaillé sur une image entouré de pixel noir.'''
    image_final = cv2.copyMakeBorder(im3, top=1, bottom=1, left=1, right=1, borderType=cv2.BORDER_CONSTANT, value=0)

    var = 1
    l = strel.build('disque', var)
    im5 = morpho.myerode(im3, l)
    while (numpy.sum(im5) != 0):
        var = var + 0.1
        l = strel.build('disque', var)
        im5 = morpho.myerode(image_final, l)
        #cv2.imshow("Image", im5)
        #key = cv2.waitKey(0)
    print(round(var*2 - 1, 5))

#riz('rice.png', 20, 15)


if(__name__ == "__main__"):
    if len(sys.argv) != 4:
        sys.exit(1)
    riz(str(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))

