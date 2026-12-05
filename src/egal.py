import cv2
import numpy
import sys

def egalhisto(im):
    i = 0
    j = 0
    qmin = 0
    qmax = 255
    N = im.shape[0] * im.shape[1]
    histo = cv2.calcHist([im], [0], None, [256], [0, 256])
    histocumul = histo.copy()

    for z in range(1, len(histo)):
        histocumul[z, 0] = histo[z, 0] + histocumul[z - 1, 0]

    while (i < im.shape[0]):
        while (j < im.shape[1]):
            im[i, j] = ((qmax - qmin)/N) * (histocumul[im[i, j], 0]) + qmin
            j = j + 1
        j = 0
        i = i + 1
    return im

def egalhisto_couleur(im):
    im[:, :, 0] = egalhisto(im[:, :, 0])
    im[:, :, 1] = egalhisto(im[:, :, 1])
    im[:, :, 2] = egalhisto(im[:, :, 2])
    return im

def egalhisto_couleur_qui_marche(im):
    im_out = cv2.cvtColor(im2, cv2.COLOR_BGR2HSV)

    h, s, v = cv2.split(im_out)

    v = egalhisto(v)

    img_eq_hsv = cv2.merge((h, s, v))
    img_eq_final = cv2.cvtColor(img_eq_hsv, cv2.COLOR_HSV2BGR)
    return img_eq_final

"""
im = cv2.imread('Images/chambre.png', cv2.IMREAD_GRAYSCALE)
ima = egalhisto(im)
cv2.imshow("Chambre", ima)

im2 = cv2.imread('Images/cerises.jpg')
#ima2 = egalhisto_couleur(im2)    #pas satisfaisant
#cv2.imshow("Image", ima2)
#key = cv2.waitKey(0)

image = egalhisto_couleur_qui_marche(im2)

cv2.imshow("Cerises", image)
key = cv2.waitKey(0)
"""



if (__name__ == "__main__"):
    if len(sys.argv) != 3:
        sys.exit(1)

    im = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE)
    im = egalhisto(im)
    cv2.imwrite(str(sys.argv[2]), im)
