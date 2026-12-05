import cv2
import numpy
import sys
from Commun import morpho, strel, myutil


def aeroport(image_entree, l, s, r, image_sortie):
    '''
    Question 1.0  :
    '''

    im = cv2.imread(image_entree, cv2.IMREAD_GRAYSCALE)

    angle = 0
    image_blanche = 255 * numpy.ones(im.shape, im.dtype)

    while(angle <= 180):
        cl = morpho.myclose(im, strel.build('line', l, angle))
        image_blanche = numpy.minimum(cl, image_blanche) #bon elle est plus complètement blanche maintenant
        angle = angle + 0.5

    im2 = 255 - myutil.seuil(image_blanche, s)
    #s2 = myutil.myseuil_interactif(image_blanche)
    #im_bin = myutil.seuil(255 - image_blanche, s2)

    """
    gamma8 = strel.build('carre', 3, None)
    while(r > 0):
        im2 = morpho.myopen(morpho.myclose(im2, gamma8), gamma8)
        r = r - 1
    #cv2.imshow("Image", im2)
    #key = cv2.waitKey(0)
    """

    gamma8 = strel.build('carre', r)
    im2 = morpho.myopen(morpho.myclose(im2, gamma8), gamma8)

    el = strel.build('carre', 1)
    #imaaaagggeee = morpho.mygrad(im2, gamma8)
    imaaaagggeee = morpho.mygrad(im2, el)
    #cv2.imshow("Image", imaaaagggeee)
    #key = cv2.waitKey(0)

    rouge = imaaaagggeee == 255

    image_sortie_return = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
    image_sortie_return[rouge] = [0, 0, 255]

    cv2.imwrite(image_sortie, image_sortie_return)

    #return image_sortie_return


#aeroport('Images/aeroport1.png', 40, 50, 1, 'result.png')



if (__name__ == "__main__"):
    if len(sys.argv) != 6:
        sys.exit(1)
    aeroport(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
