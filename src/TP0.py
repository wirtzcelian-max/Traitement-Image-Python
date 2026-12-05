import cv2
import numpy
import sys
sys.path.insert(0, '..')
from Commun import strel

image_parrot = cv2.imread('Images/parrot.jpg')



#Pour écrire une image
cv2.imwrite('out.png', image_parrot)
imagevide = numpy.zeros((300, 200, 3), numpy.uint8)
imageun = numpy.ones ((300, 200, 3), numpy.uint8)

"""
Ici, on créé une image de 200 pixels de large sur 300 de haut, avec trois canaux 
couleur, chacun codé sur 8 bits, remplie de zéros ou uns.
"""

largeur = image_parrot.shape[1]
print ('Largeur image : ' + str(largeur) + ' pixels')
hauteur = image_parrot.shape[0]
print('Hauteur image : ' + str(hauteur) + ' pixels')

pix = image_parrot[200, 300]
print('Valeur du pixel de coordonnee (300, 200) (format BVR) : ')
print(pix)
# Résultat de l'affichage : [ 29  96 218] sous format BVR
# Donc il y a 3 * largeur * longueur valeurs contenues dans une image

# On modifie la valeur du pixel (0,0)
image_parrot[0, 0] = [0, 0, 255]

# On modifie la composante bleue du pixel (3,11)
image_parrot[11, 3, 0] = 255
# On modifie la composante vert du pixel (3,11)
image_parrot[11, 3, 1] = 255

image_parrot[8, 7] = [0, 255, 0]
image_parrot[8, 8, 2] = 255

# Oui, on voit les modifications cependant elles sont petites par rapport à la taille de l'image.

#On modifie en rouge une partie de la ligne 30 de pixels
image_parrot[30,50:91] = [0,0,255] #Pas 90 car en python le 91 est la 90ème valeur
image_parrot[80, :] = [0, 0, 255] #toute la ligne



image_parrot[20:90,60] = [255,0,0] #Modifiez en bleu la colonne 60, du pixel 20 au pixel 90 exclu.
image_parrot[86,0:36] = [0,255,0] #Modifiez en vert la ligne 86, de la première colonne à la colonne 35 incluse.
image_parrot[55:,77] = [0,0,255] #Modifiez en rouge la colonne 77, de la ligne 55 jusqu'à la dernière ligne.
image_parrot[130:170,250:290] = 0.4*image_parrot[130:170,250:290] #Modifiez tous les pixels de la zone (250,130) à (290,170) en les multipliant par 2/5

im_niveau_gris = numpy.zeros((hauteur, largeur), image_parrot.dtype)
im_niveau_gris[:,:] = (numpy.uint(image_parrot[:,:,0]) + image_parrot[:,:,1] + image_parrot[:,:,2])/3

#Pour faire un seuil
s=60
im_niveau_gris[im_niveau_gris>=s]=255
im_niveau_gris[im_niveau_gris<s]=0

#image = cv2.imread('parrot.jpg', cv2.IMREAD_GRAYSCALE)


# On affiche l'image dans une fenetre
cv2.imshow("Image", image_parrot)
cv2.imshow("Image2", im_niveau_gris)
# On attend que l'utilisateur appuie sur une touche
key = cv2.waitKey(0)
'''
Si on attend pas que l'utilisateur appuie sur une touche alors le code se termine et 
donc son action d'afficher l'image aussi.
'''

#carre / diamant / disque / segment voir guide pour paramètres
test = strel.build('diamant', 150, None)
cv2.imshow('ElementStructurant', test)
cv2.waitKey(0)

'''
#On parcourt l'image
for i in range(0, hauteur):  
 for j in range(0, largeur):
'''
