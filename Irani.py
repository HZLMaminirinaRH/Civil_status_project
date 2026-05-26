import os
from datetime import datetime

def creer_dossier():
    # Chemin vers tes téléchargements
    base_path = os.path.expanduser("~/storage/downloads/Accueil_Iran")
    
    print("--- Gestion de l'accueil des familles ---")
    nom = input("Nom de la famille : ").strip().upper()
    if not nom: 
        print("Opération annulée.")
        return

    # Nouvelles questions pour la fiche récapitulative
    date_arrivee = input("Date d'arrivée (ex: 15/04/2026) : ").strip()
    nb_personnes = input("Nombre de personnes : ").strip()
    notes = input("Notes particulières (optionnel) : ").strip()

    # Création de l'arborescence
    chemin_famille = os.path.join(base_path, nom)
    
    try:
        # Création des dossiers
        for dossier in ["Passeports", "Visas", "Autres_Documents"]:
            os.makedirs(os.path.join(chemin_famille, dossier), exist_ok=True)
        
        # Création de la fiche récapitulative (Fiche_Suivi.txt)
        fiche_path = os.path.join(chemin_famille, f"Fiche_Suivi_{nom}.txt")
        with open(fiche_path, "w", encoding="utf-8") as f:
            f.write(f"RECAPITULATIF ACCUEIL FAMILLE : {nom}\n")
            f.write("="*40 + "\n")
            f.write(f"Date de création du dossier : {datetime.now().strftime('%d/%m/%Y %H:%M')}\n")
            f.write(f"Date d'arrivée prévue : {date_arrivee}\n")
            f.write(f"Nombre de membres : {nb_personnes}\n")
            f.write(f"Notes : {notes if notes else 'Aucune'}\n")
            f.write("="*40 + "\n")
            f.write("\nListe de contrôle :\n")
            f.write("[ ] Passeports scannés\n")
            f.write("[ ] Visas vérifiés\n")

        print(f"\n✅ Dossiers et Fiche de suivi créés !")
        print(f"📁 Localisation : Downloads/Accueil_Iran/{nom}")
        
    except Exception as e:
        print(f"\n❌ Erreur : {e}")

if __name__ == "__main__":
    creer_dossier()

