"""
╔══════════════════════════════════════════════════════════════╗
║   ACADCHAIN — Module Blockchain Core                         ║
║   Fichier  : blockchain.py                                   ║
║   Auteur   : Ranya Belmaachi                                 ║
║   Stack    : Python · hashlib · JSON                         ║
║   Rôle     : Définit les classes Bloc et Blockchain          ║
╚══════════════════════════════════════════════════════════════╝
"""

import hashlib
import json
import os
from datetime import datetime


# ══════════════════════════════════════════════════════════════
#   CLASSE BLOC
#   Représente un maillon de la chaîne.
#
#   Structure d'un bloc :
#   ┌──────────────────────────────────────────────────────┐
#   │  index          → position dans la chaîne (0, 1, 2…) │
#   │  timestamp      → date et heure de création          │
#   │  donnees        → dictionnaire des données           │
#   │  hash_precedent → hash du bloc d'avant               │
#   │  hash           → SHA-256 de tout ce qui précède     │
#   └──────────────────────────────────────────────────────┘
#
#   Propriété fondamentale :
#   Si UNE SEULE donnée est modifiée → le hash change
#   → la chaîne est immédiatement invalidée.
# ══════════════════════════════════════════════════════════════
class Bloc:

    def __init__(self, index: int, timestamp: str, donnees: dict, hash_precedent: str):
        """
        Initialise un bloc et calcule son hash.

        Paramètres :
            index          (int)  : position dans la chaîne
            timestamp      (str)  : horodatage de création
            donnees        (dict) : données à stocker dans ce bloc
            hash_precedent (str)  : hash SHA-256 du bloc précédent
        """
        self.index          = index
        self.timestamp      = timestamp
        self.donnees        = donnees
        self.hash_precedent = hash_precedent

        # Le hash est calculé automatiquement à la création
        self.hash = self.calculer_hash()

    def calculer_hash(self) -> str:
        """
        Calcule l'empreinte SHA-256 du bloc.

        Principe :
            1. On sérialise tous les champs en JSON (trié pour cohérence)
            2. On encode en UTF-8
            3. On applique SHA-256 via hashlib
            4. On retourne la chaîne hexadécimale (64 caractères)

        Retourne :
            str : hash hexadécimal de 64 caractères
        """
        # Sérialisation JSON triée et normalisée
        contenu = json.dumps(
            {
                "index"          : self.index,
                "timestamp"      : self.timestamp,
                "donnees"        : self.donnees,
                "hash_precedent" : self.hash_precedent
            },
            sort_keys=True,
            ensure_ascii=False
        )

        # Calcul SHA-256
        return hashlib.sha256(contenu.encode("utf-8")).hexdigest()

    def to_dict(self) -> dict:
        """
        Convertit le bloc en dictionnaire Python.
        Utilisé pour la sérialisation JSON (sauvegarde).

        Retourne :
            dict : représentation complète du bloc
        """
        return {
            "index"          : self.index,
            "timestamp"      : self.timestamp,
            "donnees"        : self.donnees,
            "hash_precedent" : self.hash_precedent,
            "hash"           : self.hash
        }

    def __repr__(self) -> str:
        """Représentation lisible du bloc pour le débogage."""
        return (
            f"Bloc("
            f"index={self.index}, "
            f"timestamp='{self.timestamp}', "
            f"hash='{self.hash[:16]}...'"
            f")"
        )


# ══════════════════════════════════════════════════════════════
#   CLASSE BLOCKCHAIN
#   Chaîne immuable de blocs de présences étudiantes.
#
#   Mécanisme de sécurité :
#   ┌─────────┐     ┌─────────┐     ┌─────────┐
#   │ Bloc #0 │────▶│ Bloc #1 │────▶│ Bloc #2 │
#   │ Genesis │     │ hash_p=H0│    │ hash_p=H1│
#   │ hash=H0 │     │ hash=H1 │     │ hash=H2 │
#   └─────────┘     └─────────┘     └─────────┘
#
#   Si Bloc #1 est modifié → H1 change → hash_p de Bloc #2
#   ne correspond plus → toute la chaîne est invalidée.
# ══════════════════════════════════════════════════════════════
class Blockchain:

    # Nom du fichier de stockage JSON
    FICHIER = "acadchain_presences.json"

    def __init__(self):
        """
        Initialise la blockchain.
        - Charge les données depuis le fichier JSON si existant
        - Crée le bloc genesis si la chaîne est vide
        """
        self.chaine = []      # Liste des blocs
        self._charger()       # Charger depuis JSON

        # Si la chaîne est vide, créer le bloc d'origine
        if not self.chaine:
            self._creer_genesis()

    # ─────────────────────────────────────────────────────────
    #   BLOC GENESIS
    # ─────────────────────────────────────────────────────────
    def _creer_genesis(self):
        """
        Crée le premier bloc de la chaîne (Bloc #0).

        Caractéristiques du genesis :
        - hash_precedent = "000...000" (64 zéros)
        - Contient uniquement un message d'initialisation
        - Ne peut jamais être modifié
        """
        genesis = Bloc(
            index          = 0,
            timestamp      = datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            donnees        = {
                "type"    : "genesis",
                "message" : "AcadChain — Initialisation du registre de présences",
                "version" : "1.0.0"
            },
            hash_precedent = "0" * 64   # Pas de bloc précédent
        )
        self.chaine.append(genesis)
        self._sauvegarder()

    # ─────────────────────────────────────────────────────────
    #   AJOUTER UN BLOC
    # ─────────────────────────────────────────────────────────
    def ajouter_bloc(self, donnees: dict) -> Bloc:
        """
        Crée un nouveau bloc et l'ajoute à la chaîne.

        Processus :
            1. Récupère le hash du dernier bloc (hash_precedent)
            2. Crée un nouveau Bloc avec les données
            3. L'ajoute à la chaîne
            4. Sauvegarde dans le fichier JSON

        Paramètres :
            donnees (dict) : données de présence à enregistrer

        Retourne :
            Bloc : le bloc nouvellement créé
        """
        bloc_precedent = self.chaine[-1]

        nouveau_bloc = Bloc(
            index          = len(self.chaine),
            timestamp      = datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            donnees        = donnees,
            hash_precedent = bloc_precedent.hash   # Lien cryptographique
        )

        self.chaine.append(nouveau_bloc)
        self._sauvegarder()

        return nouveau_bloc

    # ─────────────────────────────────────────────────────────
    #   VÉRIFIER L'INTÉGRITÉ
    # ─────────────────────────────────────────────────────────
    def verifier_chaine(self) -> tuple:
        """
        Vérifie l'intégrité cryptographique de toute la chaîne.

        Pour chaque bloc (sauf genesis), vérifie :
            1. Le hash stocké correspond au hash recalculé
               → Détecte toute modification des données
            2. Le hash_precedent correspond au hash du bloc d'avant
               → Détecte toute insertion/suppression de blocs

        Retourne :
            tuple (bool, list) :
                - bool  : True si la chaîne est valide
                - list  : détails de validation pour chaque bloc
        """
        details = []

        for i in range(1, len(self.chaine)):
            bloc_actuel    = self.chaine[i]
            bloc_precedent = self.chaine[i - 1]

            # Vérification 1 : le hash stocké est-il correct ?
            hash_recalcule = bloc_actuel.calculer_hash()
            ok_hash = (bloc_actuel.hash == hash_recalcule)

            # Vérification 2 : le lien avec le bloc précédent est-il intact ?
            ok_lien = (bloc_actuel.hash_precedent == bloc_precedent.hash)

            details.append({
                "index"        : i,
                "etudiant"     : bloc_actuel.donnees.get("etudiant", "—"),
                "ok_hash"      : ok_hash,
                "ok_lien"      : ok_lien,
                "valid"        : ok_hash and ok_lien,
                "hash_stocke"  : bloc_actuel.hash,
                "hash_recalc"  : hash_recalcule
            })

        # La chaîne est valide si TOUS les blocs sont valides
        tout_valide = all(d["valid"] for d in details) if details else True

        return tout_valide, details

    # ─────────────────────────────────────────────────────────
    #   VÉRIFIER UN BLOC PAR SON HASH
    # ─────────────────────────────────────────────────────────
    def verifier_bloc_par_hash(self, hash_cible: str) -> tuple:
        """
        Recherche et vérifie un bloc spécifique par son hash.

        Paramètres :
            hash_cible (str) : hash SHA-256 du bloc à vérifier

        Retourne :
            tuple (Bloc|None, bool) :
                - Bloc si trouvé, None sinon
                - bool : True si authentique
        """
        for bloc in self.chaine:
            if bloc.hash == hash_cible.strip():
                hash_recalcule = bloc.calculer_hash()
                authentique    = (hash_recalcule == bloc.hash)
                return bloc, authentique, hash_recalcule

        return None, False, ""

    # ─────────────────────────────────────────────────────────
    #   RECHERCHE PAR ÉTUDIANT
    # ─────────────────────────────────────────────────────────
    def chercher_etudiant(self, nom: str) -> list:
        """
        Retourne tous les blocs contenant le nom de l'étudiant.

        Paramètres :
            nom (str) : nom ou partie du nom à rechercher

        Retourne :
            list[Bloc] : liste des blocs correspondants
        """
        return [
            b for b in self.chaine[1:]
            if nom.lower() in b.donnees.get("etudiant", "").lower()
        ]

    # ─────────────────────────────────────────────────────────
    #   STATISTIQUES
    # ─────────────────────────────────────────────────────────
    def statistiques(self) -> dict:
        """
        Calcule les statistiques globales des présences.

        Retourne :
            dict : statistiques complètes
        """
        pres = self.presences()

        nb_total   = len(pres)
        nb_present = sum(1 for b in pres if "Présent" in b.donnees.get("statut", ""))
        nb_absent  = sum(1 for b in pres if "Absent"  in b.donnees.get("statut", ""))
        nb_retard  = sum(1 for b in pres if "Retard"  in b.donnees.get("statut", ""))
        taux       = round((nb_present / nb_total) * 100, 1) if nb_total > 0 else 0

        return {
            "total"    : nb_total,
            "presents" : nb_present,
            "absents"  : nb_absent,
            "retards"  : nb_retard,
            "taux"     : taux,
            "nb_blocs" : len(self.chaine)
        }

    # ─────────────────────────────────────────────────────────
    #   ACCESSEURS UTILITAIRES
    # ─────────────────────────────────────────────────────────
    def presences(self) -> list:
        """Retourne tous les blocs de présence (hors genesis)."""
        return [b for b in self.chaine if b.index > 0]

    def dernier_bloc(self) -> Bloc:
        """Retourne le dernier bloc de la chaîne."""
        return self.chaine[-1]

    def bloc_par_index(self, index: int) -> Bloc | None:
        """Retourne un bloc par son index, ou None si introuvable."""
        if 0 <= index < len(self.chaine):
            return self.chaine[index]
        return None

    # ─────────────────────────────────────────────────────────
    #   PERSISTANCE JSON
    # ─────────────────────────────────────────────────────────
    def _sauvegarder(self):
        """
        Sauvegarde toute la chaîne dans un fichier JSON.
        Chaque bloc est converti en dictionnaire via to_dict().
        """
        with open(self.FICHIER, "w", encoding="utf-8") as f:
            json.dump(
                [bloc.to_dict() for bloc in self.chaine],
                f,
                ensure_ascii=False,
                indent=2
            )

    def _charger(self):
        """
        Charge la chaîne depuis le fichier JSON si existant.
        Restaure chaque bloc avec son hash original (sans recalcul).
        """
        if not os.path.isfile(self.FICHIER):
            return

        try:
            with open(self.FICHIER, "r", encoding="utf-8") as f:
                data = json.load(f)

            for d in data:
                bloc = Bloc(
                    index          = d["index"],
                    timestamp      = d["timestamp"],
                    donnees        = d["donnees"],
                    hash_precedent = d["hash_precedent"]
                )
                # Restaurer le hash sauvegardé (ne pas recalculer)
                bloc.hash = d["hash"]
                self.chaine.append(bloc)

        except (json.JSONDecodeError, KeyError, Exception) as e:
            print(f"⚠️ Erreur de chargement : {e}")
            self.chaine = []

    def exporter_json(self) -> str:
        """
        Exporte la chaîne complète en JSON formaté.

        Retourne :
            str : représentation JSON de la blockchain
        """
        return json.dumps(
            [b.to_dict() for b in self.chaine],
            ensure_ascii=False,
            indent=2
        )

    def __len__(self) -> int:
        """Retourne le nombre de blocs dans la chaîne."""
        return len(self.chaine)

    def __repr__(self) -> str:
        """Représentation lisible de la blockchain."""
        valide, _ = self.verifier_chaine()
        return (
            f"Blockchain("
            f"blocs={len(self.chaine)}, "
            f"presences={len(self.presences())}, "
            f"valide={valide}"
            f")"
        )


# ══════════════════════════════════════════════════════════════
#   TEST RAPIDE (si exécuté directement)
# ══════════════════════════════════════════════════════════════
if __name__ == "__main__":
    print("╔══════════════════════════════════════════╗")
    print("║   AcadChain — Test du module blockchain  ║")
    print("╚══════════════════════════════════════════╝\n")

    # Créer une blockchain de test
    bc = Blockchain()
    print(f"✅ Blockchain initialisée : {bc}\n")

    # Ajouter des présences de test
    bc.ajouter_bloc({
        "etudiant"   : "Ranya Belmaachi",
        "id_etudiant": "ETU-2024-001",
        "filiere"    : "Cybersécurité",
        "matiere"    : "Blockchain & Cryptographie",
        "professeur" : "Dr. Ahmed Benali",
        "salle"      : "Amphi B",
        "statut"     : "✅  Présent(e)",
        "date"       : "2025-03-05",
        "remarque"   : ""
    })

    bc.ajouter_bloc({
        "etudiant"   : "Karim Idrissi",
        "id_etudiant": "ETU-2024-002",
        "filiere"    : "Informatique",
        "matiere"    : "Réseaux & Sécurité",
        "professeur" : "Dr. Fatima Zahra",
        "salle"      : "Salle 204",
        "statut"     : "❌  Absent(e)",
        "date"       : "2025-03-05",
        "remarque"   : "Justification fournie"
    })

    print(f"✅ 2 présences ajoutées : {bc}\n")

    # Vérifier l'intégrité
    valide, details = bc.verifier_chaine()
    print(f"🔐 Intégrité de la chaîne : {'✅ VALIDE' if valide else '❌ COMPROMISE'}")
    for d in details:
        print(f"   Bloc #{d['index']} ({d['etudiant']}) : {'✅' if d['valid'] else '❌'}")

    # Afficher les statistiques
    stats = bc.statistiques()
    print(f"\n📊 Statistiques :")
    print(f"   Total    : {stats['total']}")
    print(f"   Présents : {stats['presents']}")
    print(f"   Absents  : {stats['absents']}")
    print(f"   Taux     : {stats['taux']}%")

    print(f"\n✅ Module blockchain.py fonctionnel !")
