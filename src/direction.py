import cv2
import numpy
import sys
from Commun import morpho, strel

def direction(nom_image):
    '''
    Question 1 :
    Je pense qu'il faut conserver tout sauf le vert car le blanc est aussi composé de vert.
    '''

    #im = cv2.imread('Images/papier_35.png')
    #im = cv2.imread('Images/' + nom_image)
    im = cv2.imread(nom_image)

    #im[:, :, 1] = 0 Finalement juste garder le rouge est légèrement meilleur

    im[:, :, 0] = 0
    im[:, :, 1] = 0

    """ Question 2 : / Question 3 : """

    hauteur = im.shape[0]
    largeur = im.shape[1]

    im_niveau_gris = numpy.zeros((hauteur, largeur), im.dtype)
    im_niveau_gris[:,:] = (numpy.uint(im[:,:,0]) + im[:,:,1] + im[:,:,2])/3

    a = -90
    l = strel.build('ligne', 40, a)
    image = morpho.mygrad(im_niveau_gris, l)
    moyenne_min = numpy.mean(image)
    angle_approximatif = a

    while(a< 90):
        l = strel.build('ligne', 40, a)
        image = morpho.mygrad(im_niveau_gris, l)
        moyenne = numpy.mean(image)
        if(moyenne < moyenne_min):
            angle_approximatif = a
            moyenne_min = moyenne
        a = a + 1
        #cv2.imshow("Image", 255 - image)
        #key = cv2.waitKey(0)
        #print(moyenne)

    print(angle_approximatif)


if(__name__ == "__main__"):
    if len(sys.argv) != 2:
        sys.exit(1)
    direction(sys.argv[1])