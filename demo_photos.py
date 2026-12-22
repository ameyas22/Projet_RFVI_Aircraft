from pathlib import Path
import os
from src.inference import run

ROOT=Path(__file__).resolve().parent
OUT=ROOT/"results"/"predictions"

def main():
    print("Détection + classification d’aéronefs")
    print("Colle le chemin complet d’une image ; Entrée vide ou q pour quitter.")
    while True:
        raw=input("Image > ").strip().strip(chr(34)).strip(chr(39))
        if not raw or raw.lower() in {"q","quit","exit"}:
            print("Fin de la démo."); return
        image=Path(raw).expanduser()
        if not image.is_absolute(): image=(Path.cwd()/image).resolve()
        if not image.is_file(): print("Fichier introuvable :",image); continue
        target=OUT/(image.stem+"_prediction.jpg")
        try:
            preds,_=run(image,target)
            if not preds: print("Aucun aéronef détecté au seuil actuel.")
            for n,p in enumerate(preds,1):
                print(str(n)+". "+p["class"]+" | classification="+format(p["classification_confidence"],".1%")+" | détection="+format(p["detection_confidence"],".1%")+" | boîte="+str(p["bbox_xyxy"]))
            print("Image annotée :",target)
            try: os.startfile(str(target))
            except OSError: print("Ouvre l’image annotée manuellement si nécessaire.")
        except Exception as exc: print("Erreur pour cette image :",exc)

if __name__=="__main__": main()
