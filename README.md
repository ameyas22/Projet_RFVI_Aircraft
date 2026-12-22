# Projet RFVI — Détection et classification d’aéronefs

Dossier indépendant construit à partir du sujet PDF, du notebook fourni, des résultats et des scripts/modèles de l’archive initiale.

## Livrables
- docs/rapport_technique.pdf : rapport technique en français (18 pages).
- docs/rapport_technique.docx et docs/rapport_technique.md : versions modifiables.
- docs/soutenance_15min.pptx : support de 14 diapositives.
- docs/script_oral_15min.md : notes de présentation chronométrées.
- notebooks/finpro.ipynb : notebook source fourni.
- results/final_results.json et results/figures : résultats et figures fournies.
- src/ et models/ : code et checkpoints de démonstration de l’archive initiale.
- Setup.bat et Lancer demo photos.bat : installation et test interactif sur tes photos.

Le jeu d’images n’est pas inclus, car les pièces reçues ne précisent pas de licence de redistribution.

## Démarrer sous Windows
1. Double-clique une fois sur Setup.bat. Il crée .venv puis installe PyTorch CPU et les dépendances. Internet et plusieurs Go libres sont nécessaires.
2. Double-clique sur Lancer demo photos.bat.
3. À Image >, colle le chemin complet d’une photo, par exemple "C:\Users\pc\Pictures\avion.jpg", puis appuie Entrée. Entrée sur une ligne vide ou q quitte la démo.
4. La console montre la classe, les confiances et la boîte. L’image annotée est enregistrée dans results\predictions et ouverte par Windows.

N’ouvre pas un fichier .py pour choisir une application. Utilise les fichiers .bat : ils appellent le Python de l’environnement virtuel et évitent la fenêtre Windows « Select an app to open python ».

### PowerShell
Depuis ce dossier : .\Setup.bat puis .\Lancer demo photos.bat
Depuis un autre dossier : & "C:\chemin\Projet_RFVI_Aircraft\Lancer demo photos.bat"
### CMD
Depuis ce dossier : Setup.bat puis Lancer demo photos.bat. N’ajoute pas & au début de la commande CMD.

Après installation, pour une photo unique : .\.venv\Scripts\python.exe -m src.inference --image "C:\Users\pc\Pictures\avion.jpg" --output "results\predictions\avion_prediction.jpg"

## Résultats et provenance
Les métriques du rapport proviennent de results/final_results.json. Random Forest + OOB est évalué sur validation : 41,24 % d’exactitude et 42,44 % de macro-F1. OOB n’est pas un score test. Le meilleur classifieur du protocole A est le ResNet50 fine-tuné.

Les checkpoints de démonstration proviennent de l’archive initiale. Les fichiers ne contiennent pas d’empreinte permettant de confirmer qu’ils sont exactement ceux associés aux métriques récentes du notebook. La démo photo utilise les poids inclus.

Vérifie les conditions du dataset avant tout partage. Usage pédagogique uniquement ; aucun usage de ciblage, renseignement ou décision opérationnelle. Compléter les noms du groupe et confirmer l’approbation du sujet avant la remise.