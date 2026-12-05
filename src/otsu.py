import cv2
import numpy
import sys
from Commun import morpho, strel, myutil

def fonction_otsu(im):
    N = im.shape[0] * im.shape[1]
    mu = numpy.average(im)
    histo = cv2.calcHist([im], [0], None, [256], [0, 256])
    g1 = histo[0, 0]
    mu1 = 0
    g2 = N - g1
    if(g2 != 0):
        mu2 = (mu * N) / abs(g2)
    else:
        mu2 = 0
    best_var_inter = ((g1 * g2) / (N * N)) * (mu1 - mu2) * (mu1 - mu2)
    best_seuil = 0

    s = 1
    while(s < 255):
        mu1 = (mu1 * g1) + s * histo[s, 0]
        mu2 = (mu2 * g2) - s * histo[s, 0]

        g1 = g1 + histo[s, 0]
        g2 = g2 - histo[s, 0]

        mu1 = mu1 / g1
        mu2 = mu2 / g2

        if((N * N) * (mu1 - mu2) * (mu1 - mu2) != 0):
            if((((g1 * g2) / (N * N) )* (mu1 - mu2) * (mu1 - mu2)) > best_var_inter):
                best_var_inter = (((g1 * g2) / (N * N)) * (mu1 - mu2) * (mu1 - mu2))
                best_seuil = s

        s = s + 1

    return best_seuil

if (__name__ == "__main__"):
    if len(sys.argv) != 2:
        sys.exit(1)

    im = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE)

    s = fonction_otsu(im)
    print(s)
    im = myutil.seuil(im, s)

    #cv2.imshow("Image", im)
    #key = cv2.waitKey(0)
    #cv2.imwrite(str(sys.argv[2]), im)
