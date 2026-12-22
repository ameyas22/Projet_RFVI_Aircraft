# Script oral — 15 minutes

Compléter les noms du groupe et confirmer le sujet avec l’encadrant.

Temps | Diapo | À présenter
---|---:|---
0:00–0:50 | 1 | Présenter le sujet et le groupe ; préciser le cadre académique.
0:50–1:50 | 2 | Expliquer la question et les trois objectifs du pipeline.
1:50–2:50 | 3 | Décrire les 34 classes, le déséquilibre et l’absence de licence indiquée.
2:50–3:55 | 4 | Présenter les protocoles A, B, C et l’audit des quasi-doublons.
3:55–5:00 | 5 | Décrire HOG/LBP, SVM et Random Forest ; expliquer OOB.
5:00–6:10 | 6 | Comparer ResNet gelé, DINO, autoencodeur et fine-tuning.
6:10–7:10 | 7 | Présenter les méthodes d’ensemble et le stacking hors pli.
7:10–8:10 | 8 | Expliquer la détection YOLO et les métriques.
8:10–9:10 | 9 | Comparer l’évaluation conditionnelle et bout en bout.
9:10–10:25 | 10 | Présenter accuracy, macro-F1 et top-3 du protocole A.
10:25–11:25 | 11 | Décrire CBIR, calibration et confiance.
11:25–12:20 | 12 | Expliquer les principales causes d’erreur.
12:20–13:20 | 13 | Interpréter sans confondre validation, OOB et test.
13:20–14:15 | 14 | Présenter les limites et les précautions d’usage.
14:15–15:00 | 14 | Conclure et annoncer les pistes d’amélioration.

## Transitions

- Le protocole A part d’un objet déjà localisé ; passons maintenant à l’image complète.
- OOB sert de diagnostic pour la forêt, mais ne remplace pas le jeu de test.
- Le score conditionnel ne compte pas les avions manqués ; C réintroduit ces erreurs.
- La licence et la provenance des poids font partie de la reproductibilité.