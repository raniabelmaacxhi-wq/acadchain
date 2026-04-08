# 🎓 AcadChain — Blockchain Suivi des Présences

> Système sécurisé de suivi des présences étudiantes basé sur la technologie blockchain.
> Chaque enregistrement devient un bloc immuable, hashé en SHA-256 et chaîné cryptographiquement.

---

## 📋 Présentation du projet

**AcadChain** adapte le principe de la **blockchain** pour sécuriser le suivi des présences étudiantes. Contrairement à une base de données classique, les enregistrements sont **immuables** : toute tentative de modification est immédiatement détectée grâce aux empreintes cryptographiques SHA-256.

### 🎯 Objectifs pédagogiques

| Objectif | Implémentation |
|---|---|
| Enregistrer des données | Formulaire Streamlit → `ajouter_bloc()` |
| Générer un hash | `hashlib.sha256()` sur le contenu JSON |
| Stocker dans une blockchain | Classe `Blockchain` + liste chaînée de `Bloc` |
| Vérifier l'authenticité | Recalcul du hash + comparaison |
| Valider la chaîne | Vérification de chaque lien `hash_precedent` |

---

## 🗂 Structure du projet

```
acadchain/
│
├── app.py                      ← Interface Streamlit (6 pages)
├── blockchain.py               ← Module core : classes Bloc et Blockchain
├── requirements.txt            ← Dépendances Python
├── README.md                   ← Documentation
└── acadchain_presences.json    ← Base de données blockchain (auto-généré)
```

---

## ⚙️ Installation et lancement

### Prérequis
- Python 3.10 ou supérieur
- pip

### Étapes

```bash
# 1. Cloner ou télécharger le projet
cd acadchain

# 2. Installer les dépendances
pip install -r requirements.txt

# 3. Lancer l'application
streamlit run app.py
```

L'application s'ouvre automatiquement sur :
```
http://localhost:8501
```

---

## 🧱 Architecture Blockchain

### Principe de chaînage

```
┌──────────────────────┐
│     BLOC #0          │
│     (Genesis)        │
│  hash_precedent: 000 │
│  hash: H0            │
└──────────┬───────────┘
           │ hash_precedent = H0
           ▼
┌──────────────────────┐
│     BLOC #1          │
│  Étudiant: Ranya     │
│  Statut: Présent     │
│  hash_precedent: H0  │
│  hash: H1            │
└──────────┬───────────┘
           │ hash_precedent = H1
           ▼
┌──────────────────────┐
│     BLOC #2          │
│  Étudiant: Karim     │
│  Statut: Absent      │
│  hash_precedent: H1  │
│  hash: H2            │
└──────────────────────┘
```

### Calcul du hash SHA-256

```python
import hashlib, json

contenu = json.dumps({
    "index"          : 1,
    "timestamp"      : "2025-03-05 09:30:00",
    "donnees"        : {"etudiant": "Ranya", "statut": "Présent"},
    "hash_precedent" : "abc123..."
}, sort_keys=True)

hash = hashlib.sha256(contenu.encode("utf-8")).hexdigest()
# → "a3f8c2d1e4b5..." (64 caractères hexadécimaux)
```

### Détection de falsification

```python
# Si quelqu'un modifie les données...
bloc.donnees["statut"] = "Présent"  # Était "Absent"

# Le hash recalculé sera DIFFÉRENT du hash stocké
hash_recalcule = bloc.calculer_hash()
hash_stocke    = bloc.hash

# → hash_recalcule ≠ hash_stocke → FRAUDE DÉTECTÉE ✅
```

---

## 📱 Pages de l'application

| Page | Icône | Description |
|---|---|---|
| Tableau de bord | 🏠 | Vue d'ensemble, métriques, derniers enregistrements |
| Enregistrer | 📝 | Formulaire de saisie d'une présence → création d'un bloc |
| Vérifier | 🔍 | Vérification d'un bloc par son hash · Recherche étudiant |
| Explorer | ⛓ | Visualisation complète de tous les blocs de la chaîne |
| Statistiques | 📊 | Taux de présence, graphiques, liste complète |
| Valider | 🛡 | Audit cryptographique complet + simulation de falsification |

---

## 🗃 Format des données (JSON)

### Structure d'un bloc de présence

```json
{
  "index": 1,
  "timestamp": "2025-03-05 09:30:00",
  "donnees": {
    "etudiant"   : "Ranya Belmaachi",
    "id_etudiant": "ETU-2024-001",
    "filiere"    : "Cybersécurité",
    "matiere"    : "Blockchain & Cryptographie",
    "professeur" : "Dr. Ahmed Benali",
    "salle"      : "Amphi B",
    "statut"     : "✅  Présent(e)",
    "date"       : "2025-03-05",
    "remarque"   : ""
  },
  "hash_precedent": "000000...genesis...000000",
  "hash": "a3f8c2d1e4b567890abcdef1234567890abcdef1234567890abcdef1234567890"
}
```

---

## 🔐 Stack technique

| Technologie | Rôle |
|---|---|
| 🐍 Python 3.x | Langage principal |
| ⚡ Streamlit | Interface web interactive |
| 🔐 hashlib | Calcul des hash SHA-256 |
| 📦 JSON | Stockage persistant des blocs |
| 🧱 blockchain.py | Module core (classes Bloc & Blockchain) |

---

## 👩‍💻 Auteur

**Ranya Belmaachi** — Projet académique Blockchain & Cybersécurité

---

## 📄 Licence

Projet pédagogique — Usage académique libre.
