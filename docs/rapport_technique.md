# Rapport technique — Projet RFVI

Master 2 — I2A • UMBB
Groupe : à compléter • Encadrant : à compléter • Approbation : à confirmer

## Résumé
Le projet traite la détection d’aéronefs, leur classification parmi 34 classes et la recherche d’images similaires. Il compare des descripteurs HOG/LBP, des représentations ResNet50 et DINO, un autoencodeur, des méthodes d’ensemble et un détecteur YOLO11n.

Sur le protocole A, le ResNet50 fine-tuné rééquilibré obtient 86,15 % d’exactitude, 86,53 % de macro-F1 et 93,02 % de top-3 sur le test. YOLO atteint 91,98 % de mAP@0,50. En bout en bout, le protocole C donne 77,00 % d’exactitude et 58,52 % de macro-F1 global avec le fond.

Le Random Forest est bien évalué : sur validation, Random Forest + OOB obtient 41,24 % d’exactitude et 42,44 % de macro-F1. Le score OOB n’est pas un score test indépendant.

## Méthode et périmètres
Le protocole A classe des recadrages annotés. Le protocole B mesure la classification conditionnellement aux détections appariées ; le protocole C mesure la chaîne sur images entières et tient compte des omissions et détections hors périmètre. Ces scores ne sont pas directement interchangeables.

## Données et limites
Les partitions comprennent 20 281 recadrages d’entraînement, 5 005 de validation et 1 791 de test. L’audit dHash signale des candidats quasi-doublons (274 validation, 105 test) à vérifier. La licence de redistribution des images n’est pas documentée dans les pièces reçues ; le jeu d’images n’est donc pas inclus.

Les poids fournis pour le démonstrateur proviennent de l’archive initiale et ne sont pas rattachés par empreinte au fichier de métriques le plus récent. Une réévaluation indépendante, un audit des splits et la consignation des checkpoints sont nécessaires avant généralisation.

## Références principales
Sujet RFVI fourni ; notebook finpro.ipynb ; resultats_notebook.zip. Dalal & Triggs (2005), HOG, DOI 10.1109/CVPR.2005.177. Breiman (2001), Random Forests, DOI 10.1023/A:1010933404324. He et al. (2016), ResNet, CVPR. Caron et al. (2021), DINO, ICCV.