import cv2
import numpy
#import strel

def myerode(image, el):
    im = cv2.erode(image, el)
    return im

def mydilate(image, el):
    im = cv2.dilate(image, el[::-1,::-1])
    return im

def mygrad(image, el):
    return mydilate(image, el) - myerode(image, el)
    #ATTENTION SI L'ORIGINE EST PAS COMPRIS ON PEUT AVOIR DES VALEURS NEGATIVES

def myopen(image, el):
    im = myerode(image, el)
    im2 = mydilate(im, el)
    return im2

def myclose(image, el):
    im = mydilate(image, el)
    im2 = myerode(im, el)
    return im2


"""
im = cv2.imread('Images/papier_35.png')
l = strel.build('diamond', 4)
i = myopen(im,l)

cv2.imshow("Image", i)
key = cv2.waitKey(0)
i = myopen(i,l)
i = myopen(i,l)
i = myopen(i,l)
cv2.imshow("Image", i)
key = cv2.waitKey(0)

C'est pareil donc c'est bien idempotent.
"""

def tophat(im,el):
    return im - myopen(im,el)

def bottomhat(im,el):
    return myclose(im,el) - im


def myconddilat(R, M, E):
    dilated = mydilate(M, E)
    result = numpy.minimum(dilated, R)
    return result

def myconderode(R, M, E):
    eroded = myerode(M, E)
    result = numpy.maximum(eroded, R)
    return result


def myreconinf(R, M, E):
    result = M.copy()
    while True:
        img_aux = myconddilat(R, result, E)
        if numpy.array_equal(img_aux, result):
            break
        else:
            result = img_aux.copy()
    return result

def myreconsup(R, M, E):
    result = M.copy()
    while True:
        img_aux = myconderode(R, result, E)
        if numpy.array_equal(img_aux, result):
            break
        else:
            result = img_aux.copy()
    return result




"""
im = cv2.imread('Images/chien.png', cv2.IMREAD_GRAYSCALE)
mask_inf = cv2.imread('Images/mask_inf.png', cv2.IMREAD_GRAYSCALE)
E = strel.build('disk', 5)

result_reconinf = myreconinf(im, mask_inf, E)
cv2.imshow('Reconstruction Inférieure', im)
cv2.waitKey(0)
"""

"""
def OuvertureReconstruct(Image, el_op, el_rec):
    return myreconinf(Image, el_op, el_rec)

im = cv2.imread('Images/chien.png', cv2.IMREAD_GRAYSCALE)

E = strel.build('disk', 20)
F = strel.build('carre', 1, None)

result_reconinf = OuvertureReconstruct(im, F, E)
cv2.imshow('Reconstruction Inférieure', result_reconinf)
cv2.waitKey(0)
"""

def myopenrec(image, el_op, el_rec):
    marqueur = myopen(image, el_op)
    result = myreconinf(image, marqueur, el_rec)
    return result

def mycloserec(image, el_op, el_rec):
    marqueur = myclose(image, el_op)
    result = myreconsup(image, marqueur, el_rec)
    return result

"""
im = cv2.imread('Images/chien.png', cv2.IMREAD_GRAYSCALE)
E1 = strel.build('disk', 20)
E2 = strel.build('square', 1)

result_opencond = myopenrec(im, E1, E2)
result_closecond = mycloserec(im, E1, E2)

cv2.imshow('Ouverture par reconstruction', result_opencond)
cv2.imshow('Fermeture par reconstruction', result_closecond)
cv2.waitKey(0)
cv2.destroyAllWindows()
"""