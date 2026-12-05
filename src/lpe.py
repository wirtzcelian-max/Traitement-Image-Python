import cv2
import numpy
import sys
from Commun import morpho, strel, myutil

def eau(image_grad, marqueur_objet, marqueur_pas_objet, el):
    L = [[] for i in range(257)]
    im = numpy.zeros((image_grad.shape[0], image_grad.shape[1]), image_grad.dtype)
    i = 0
    j = 0
    n = 0

    while (i < image_grad.shape[0]):
        while (j < image_grad.shape[1]):
            if (marqueur_objet[i, j] != 0):
                n = image_grad[i, j]
                L[n].append([1, [i, j]])
            else:
                if (marqueur_pas_objet[i, j] != 0):
                    n = image_grad[i, j]
                    L[n].append([2, [i, j]])
            j = j + 1
        j = 0
        i = i + 1

    min = 0
    x = [0, [0, 0]]
    el2 = el.copy()
    coord = [0 , 0]
    i2 = 0
    j2 = 0

    while(min < 255):
        #print(min)
        while(min < 255 and len(L[min]) == 0):
            min = min + 1
        #print("ho")
        #print(min)
        if(min <= 255 and len(L[min]) != 0):
            x = L[min][0]
            [m, [i, j]] = x
            L[min].pop(0)
            if(im[i,j] == 0):
                im[i, j] = m
                el = el2.copy()
                while(len(el) > 0):
                    y = el[0]
                    el.pop(0)
                    i2, j2 = i + y[0], j + y[1]
                    if(i2 >= 0 and j2 >= 0 and i2 < image_grad.shape[0] and j2 < image_grad.shape[1]):
                        if (im[i2, j2] == 0):
                            n = image_grad[i2, j2]
                            if(n < min):
                                min = n
                            L[n].append([m, [i2, j2]])

    gamma8 = strel.build("carre", 1, None)
    im2 = morpho.mygrad(im, gamma8)

    #cv2.imshow("Image", im * 100)
    #key = cv2.waitKey(0)

    rouge = im2 != 0

    image_sortie_return = cv2.cvtColor(im2, cv2.COLOR_GRAY2BGR)
    image_sortie_return[rouge] = [0, 0, 255]
    return image_sortie_return

"""
im = cv2.imread('Images/route.png', cv2.IMREAD_GRAYSCALE)
gamma8 = strel.build("carre", 1)
gamma8_liste = strel.build_as_list("carre", 1, None)      #sous forme de liste
g = morpho.mygrad(im, gamma8)

m1 = cv2.imread('Images/route_bitume.png', cv2.IMREAD_GRAYSCALE)
m2 = cv2.imread('Images/route_foret.png', cv2.IMREAD_GRAYSCALE)

im2 = eau(g, m1, m2, gamma8_liste)
cv2.imshow("Image", im2)
key = cv2.waitKey(0)
"""

if (__name__ == "__main__"):
    if len(sys.argv) != 5:
        sys.exit(1)

    im = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE)
    gamma8 = strel.build("carre", 1)
    gamma8_liste = strel.build_as_list("carre", 1, None)  # sous forme de liste
    g = morpho.mygrad(im, gamma8)

    m1 = cv2.imread(sys.argv[2], cv2.IMREAD_GRAYSCALE)
    m2 = cv2.imread(sys.argv[3], cv2.IMREAD_GRAYSCALE)

    ima = eau(g, m1, m2, gamma8_liste)
    mask = (ima[:, :, 2] == 255)
    image_finale = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
    image_finale[mask] = [0, 0, 255]

    cv2.imwrite(sys.argv[4], image_finale)