import cv2
import numpy
import sys
from Commun import morpho, strel, myutil


def riz(nom_image, r, s):

    ''' Question 1 et 2 : '''

    im = cv2.imread(nom_image, cv2.IMREAD_GRAYSCALE)
    el = strel.build("disque", r, None)
    im2 = morpho.tophat(im, el)
    im3 = myutil.seuil(im2, s)
    gamma8 = strel.build("carre", 1, None)
    im4 = morpho.myopenrec(im3, gamma8, gamma8)
    #cv2.imshow("Image", im4)
    #cv2.waitKey(0)

    M = numpy.zeros((im4.shape[0], im4.shape[1]), im.dtype)
    i = 0
    while(i < im4.shape[0]):
        M[i, 0] = min(im4[i, 0], 255)
        M[i, M.shape[1] - 1] = min(im4[i, M.shape[1] - 1], 255)
        i = i + 1
    i = 0
    while(i < im4.shape[1]):
        M[0, i] = min(im4[0, i], 255)
        M[M.shape[0] - 1, i] = min(im4[M.shape[0] - 1, i], 255)
        i = i + 1

    M = morpho.myreconinf(im4, M, gamma8)
    #cv2.imshow("Image", M)
    #cv2.waitKey(0)
    im5 = im4 - M
    im_sans_riz_bordure = im5.copy()
    #cv2.imshow("Image", im5)
    #cv2.waitKey(0)

    ''' Question 3 : '''

    nb_grains = 0
    i = 0
    j = 0
    while( i < im5.shape[0]):
        while( j < im5.shape[1]):
            if im5[i, j] == 255:
                M[i, j] = 255
                M = morpho.myreconinf(im5, M, gamma8)
                nb_grains = nb_grains + 1
                im5 = im5 - M
            j = j + 1
        j = 0
        i = i + 1
    #print(nb_grains)

    ''' 
    Partie 2 : 
            Question 1 :    voir im_sans_riz_bordure
            Question 2 :
    '''

    num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(im_sans_riz_bordure, connectivity=8)

    for i in range(1, num_labels):
        x, y, larg, haut, area = stats[i]
        longueur = max(larg, haut)
        largeur = min(larg, haut)

        print("Le grain n°" + str(i) + " est de largeur : " + str(largeur) + " pixels et de longueur : " + str(longueur) + " pixels.")


riz('rice.png', 20, 45)

"""
if (__name__ == "__main__"):
    if len(sys.argv) != 4:
        sys.exit(1)
    riz(str(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
"""


