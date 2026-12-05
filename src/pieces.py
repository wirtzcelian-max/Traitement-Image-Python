import cv2
import numpy
import sys
import math
from Commun import morpho, strel, myutil

def pieces(im, var_seuil, var_rayon, var_h):
    gamma8 = strel.build("carre", 1)
    gamma8_liste = strel.build_as_list("carre", 1, None)
    #disque = strel.build("disque", 60)  # 50 c'est pas mal, 60 c'est quasi parfait
    disque = strel.build("disque", var_rayon)
    n = 0
    while(n < 15):
        
        im = morpho.myopenrec(im, disque, disque)
        im = morpho.mycloserec(im, disque, disque)
        n = n + 1

    disque = strel.build("disque", 4)
    im = morpho.myclose(im, disque)
    im = myutil.seuil(im, var_seuil)
    #im = myutil.seuil(im, 157)
    #s = myutil.myseuil_interactif(im)
    #im_bin = myutil.seuil(im,s)
    disque = strel.build("disque", 15)
    im = morpho.myopen(im, disque)  #enleve ce que le seuil a laissé
    im_grad = morpho.mygrad(im, gamma8)

    A = [[0 for _ in range(im.shape[1])] for _ in range(im.shape[0])]

    i = 0
    j = 0
    marqueur_pas_obj = [-1, -1]
    while (i < im.shape[0]):
        while (j < im.shape[1]):
            if(marqueur_pas_obj == [-1, -1] and im[i, j] == 0 and i != 0 and j != 0):
                marqueur_pas_obj = [i, j]
            A[i][j] = 0
            j = j + 1
        i = i + 1
        j = 0

    im2 = im.copy()
    val = 1
    while(numpy.sum(im2) > 0):
        grad = morpho.mygrad(im2, gamma8)
        im3 = im2.copy()
        im2 = numpy.minimum(im2 - grad, im2) #Le gradient seul n'est pas parfait, avec le minimum je suis certains de ne rien ajouter
        im3 = im3 - im2
        for i in range(im3.shape[0]):
            for j in range(im3.shape[1]):
                if im3[i, j] > 0:
                    A[i][j] = val
        val += 1

    A = numpy.array(A)
    A_norm = ((A - A.min()) / (A.max() - A.min()) * 255).astype(numpy.uint8)
    i = 0
    j = 0
    while (i < im.shape[0]):
        while (j < im.shape[1]):
            im[i, j] = A_norm[i][j]
            j = j + 1
        i = i + 1
        j = 0

    im_temp = morpho.myreconinf(im, im - var_h, gamma8)
    #im_temp = morpho.myreconinf(im, im - 170, gamma8)
    im = im - im_temp
    im = myutil.seuil(im, 20)

    #M = numpy.zeros((im.shape[0], im.shape[1]), im.dtype)
    nb_piece = 0
    i = 0
    j = 0
    MegaM = []
    while (i < im.shape[0]):
        while (j < im.shape[1]):
            if im[i, j] == 255:
                M = numpy.zeros((im.shape[0], im.shape[1]), im.dtype)
                M[i, j] = 255
                M = morpho.myreconinf(im, M, gamma8)
                nb_piece = nb_piece + 1
                im = im - M
                MegaM.append(M)
            j = j + 1
        j = 0
        i = i + 1
    #print(nb_piece)




    liste = [[] for i in range(256)]
    image_remplie = numpy.zeros((im_grad.shape[0], im_grad.shape[1]), im_grad.dtype)
    i = 0
    j = 0
    n = 0

    while (i < im_grad.shape[0]):
        while (j < im_grad.shape[1]):
            for idx, an_element in enumerate(MegaM):
                if (an_element[i, j] != 0):
                    n = im_grad[i, j]
                    liste[n].append([idx + 2, [i, j]])
                else:
                    if (marqueur_pas_obj == [i, j]):
                        n = im_grad[i, j]
                        liste[n].append([1, [i, j]])
            j = j + 1
        j = 0
        i = i + 1

    min = 0
    x = [0, [0, 0]]
    el2 = gamma8_liste.copy()
    coord = [0, 0]
    i2 = 0
    j2 = 0

    while (min < 255):
        # print(min)
        while (min < 255 and len(liste[min]) == 0):
            min = min + 1
        #print(min)
        if (min <= 255 and len(liste[min]) != 0):
            x = liste[min][0]
            [m3, [i, j]] = x
            liste[min].pop(0)
            if (image_remplie[i, j] == 0):
                image_remplie[i, j] = m3 * 254/(nb_piece + 2)
                el = gamma8_liste.copy()
                while (len(el) > 0):
                    y = el[0]
                    el.pop(0)
                    i2, j2 = i + y[0], j + y[1]
                    if (i2 >= 0 and j2 >= 0 and i2 < im_grad.shape[0] and j2 < im_grad.shape[1]):
                        if (image_remplie[i2, j2] == 0):
                            n = im_grad[i2, j2]
                            if (n < min):
                                min = n
                            if [m3, [i2, j2]] not in liste[n]:
                                liste[n].append([m3, [i2, j2]])

    image_remplie[image_remplie < 254/(nb_piece + 2)] = 0

    im = myutil.seuil(morpho.mygrad(image_remplie, gamma8), 1)
    image_remplie = morpho.mygrad(myutil.seuil(image_remplie, 1), gamma8)

    im = im - image_remplie

    rouge = im != 0

    image_sortie_return = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
    image_sortie_return[rouge] = [0, 0, 255]
    return image_sortie_return



if (__name__ == "__main__"):
    if len(sys.argv) != 6:
        sys.exit(1)

    im = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE)
    #im = cv2.imread('Images/coins.jpg', cv2.IMREAD_GRAYSCALE)
    #im = cv2.imread('temp.jpg', cv2.IMREAD_GRAYSCALE)
    gamma8_liste = strel.build_as_list("carre", 1, None)      #sous forme de liste

    ima = pieces(im, int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    #ima = pieces(im, 157, 60, 170)

    #cv2.imshow("Image", ima)
    #key = cv2.waitKey(0)
    #cv2.imwrite("temp.jpg", ima)

    mask = (ima[:, :, 2] == 255)
    image_finale = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
    image_finale[mask] = [0, 0, 255]

    cv2.imwrite(str(sys.argv[5]), image_finale)