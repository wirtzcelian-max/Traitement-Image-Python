# Traitement d'image : Morphologie mathématique en Python

Travaux pratiques de traitement d'image par morphologie mathématique, réalisés
en 2ᵉ année d'école d'ingénieur. Les scripts utilisent OpenCV et NumPy.

## Structure

```
src/
  Commun/
    morpho.py       Opérations morphologiques (érosion, dilatation, ouverture, fermeture,
                    reconstruction, tophat, bottomhat…)
    strel.py        Construction d'éléments structurants (disque, carré, diamant, ligne)
    myutil.py       Utilitaires (seuillage, seuillage interactif)
  aeroport.py       Détection de pistes d'aéroport par fermetures multi-angles
  direction.py      Estimation de l'orientation dominante d'une image
  egal.py           Égalisation d'histogramme (niveaux de gris et couleur)
  lpe.py            Ligne de partage des eaux (watershed)
  otsu.py           Seuillage automatique par la méthode d'Otsu
  pieces.py         Séparation et comptage de pièces de monnaie
  riz.py            Comptage et mesure de grains de riz
  riz_TP3.py        Estimation du diamètre de grains de riz par érosion itérative
  TP0.py            Introduction à OpenCV (manipulation de pixels)
  TP1.py            Introduction à l'érosion et la dilatation
images/
  inputs/           Images sources utilisées par les scripts
  results/          Exemples de résultats produits
sujets/             Sujets de TP (PDF)
```

## Prérequis

```
pip install opencv-python numpy
```

## Utilisation

Les scripts principaux s'appellent en ligne de commande depuis `src/` :

```bash
# Détection de pistes d'aéroport
python aeroport.py ../images/inputs/airport/aeroport1.png 40 50 1 result.png

# Estimation de l'orientation d'une image
python direction.py ../images/inputs/orientation/papier_35.png

# Égalisation d'histogramme
python egal.py ../images/inputs/histogrammes/chambre.png result.png

# Seuillage automatique Otsu
python otsu.py ../images/inputs/histogrammes/ville.png

# Ligne de partage des eaux
python lpe.py ../images/inputs/watershed/route.png ../images/inputs/watershed/route_bitume.png ../images/inputs/watershed/route_foret.png result.png

# Séparation de pièces de monnaie
python pieces.py ../images/inputs/watershed/coins.jpg 157 60 170 result.png

# Comptage de grains de riz
python riz_TP3.py ../images/inputs/histogrammes/brain.png 20 15
```

## Aperçu des résultats

| Algorithme | Exemple |
|---|---|
| Pistes d'aéroport | ![](images/results/pistes-aeroport-original.png) |
| Orientation | ![](images/results/orientation-original-35.png) |
| Égalisation | ![](images/results/egalisation-chambre-original.png) |
| Otsu | ![](images/results/otsu-ville-original.png) |
| Watershed | ![](images/results/partage-des-eaux-original.png) |
| Pièces | ![](images/results/pieces-coins-original.png) |
