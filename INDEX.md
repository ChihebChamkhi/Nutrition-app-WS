# 📚 Index Complet - Nutrition & Bien-être

## 📖 Fichiers de Documentation

| Fichier | Description |
|---------|-------------|
| **README.md** | Documentation principale du projet |
| **QUICK_START.md** | Guide de démarrage rapide (5 minutes) |
| **SETUP.md** | Instructions d'installation détaillées |
| **PROJECT_STATUS.md** | État actuel et fonctionnalités |
| **SPARQL_EXAMPLES.md** | Exemples de requêtes pour toutes les classes |
| **backend/examples/example_queries.md** | Requêtes SPARQL supplémentaires |

## 🗂️ Structure du Projet

```
nutritionApp/
├── 📄 README.md                    # Documentation principale
├── 📄 QUICK_START.md              # Démarrage rapide
├── 📄 SETUP.md                    # Installation complète
├── 📄 PROJECT_STATUS.md           # État du projet
├── 📄 SPARQL_EXAMPLES.md          # Exemples de requêtes
├── 📄 INDEX.md                    # Ce fichier
│
├── backend/                       # Backend Python FastAPI
│   ├── __init__.py
│   ├── main.py                    # Application FastAPI
│   ├── config.py                  # Configuration
│   ├── requirements.txt           # Dépendances Python
│   ├── test_components.py         # Tests
│   ├── start_backend.bat          # Script de démarrage
│   │
│   ├── services/                  # Services
│   │   ├── __init__.py
│   │   ├── sparql_converter.py   # Conversion NL→SPARQL
│   │   └── fuseki_client.py       # Client Fuseki
│   │
│   └── examples/                   # Exemples
│       ├── __init__.py
│       └── example_queries.md     # Requêtes SPARQL
│
└── frontend/                      # Frontend React
    ├── package.json               # Config npm
    ├── start_frontend.bat         # Script de démarrage
    │
    ├── public/
    │   └── index.html             # HTML principal
    │
    └── src/
        ├── index.js               # Point d'entrée
        ├── index.css              # Styles globaux
        ├── App.js                 # Composant principal
        ├── App.css                # Styles App
        │
        └── components/            # Composants React
            ├── Header.js
            ├── Header.css
            ├── QueryInput.js
            ├── QueryInput.css
            ├── ResultsDisplay.js
            └── ResultsDisplay.css
```

## 🎯 Par Où Commencer ?

### ⚡ Vous voulez démarrer rapidement ?
➡️ Lisez [QUICK_START.md](QUICK_START.md)

### 🔧 Besoin d'installer tout le projet ?
➡️ Lisez [SETUP.md](SETUP.md)

### 💡 Besoin d'exemples de requêtes ?
➡️ Consultez [SPARQL_EXAMPLES.md](SPARQL_EXAMPLES.md)

### 📊 Vérifier l'état du projet ?
➡️ Voir [PROJECT_STATUS.md](PROJECT_STATUS.md)

### 📖 Documentation complète ?
➡️ Lisez [README.md](README.md)

## 🚀 Démarrage Rapide (3 étapes)

### 1️⃣ Lancer Fuseki
```bash
java -jar fuseki-server.jar
```

### 2️⃣ Lancer le Backend
```bash
cd backend
start_backend.bat
```

### 3️⃣ Lancer le Frontend
```bash
cd frontend
start_frontend.bat
```

**C'est tout !** Accédez à http://localhost:3000

## 📋 Classes d'Ontologie

Le système supporte ces 13 classes :

1. **Allergy** (Allergie) - Allergies alimentaires
2. **Diet** (Régime) - Types de régimes alimentaires
3. **Disease** (Maladie) - Conditions médicales
4. **Food** (Aliment) - Aliments et leurs propriétés
5. **FoodPreference** (Préférence) - Préférences alimentaires
6. **Nutrient** (Nutriment) - Composants nutritionnels
7. **NutritionalProfile** (Profil) - Profils nutritionnels
8. **Person** (Personne) - Personnes/patients
9. **PhysicalActivity** (Activité) - Activités physiques
10. **PhysicalGoal** (Objectif) - Objectifs physiques
11. **Recipe** (Recette) - Recettes recommandées
12. **Sleep** (Sommeil) - Habitudes de sommeil
13. **TroubleSommeil** (Trouble) - Troubles du sommeil

## 💡 Exemples de Questions

### Questions Simples
- "Quels sont les aliments ?"
- "Quels nutriments sont essentiels ?"

### Questions Complexes
- "Quels aliments sont adaptés pour une allergie aux noix ?"
- "Que recommander pour un régime végétarien avec intolérance au lactose ?"
- "Quels aliments riches en protéines pour sportifs ?"

### Questions Personnalisées
- "Quels sont les objectifs nutritionnels pour une personne diabétique ?"
- "Comment gérer un trouble du sommeil avec la nutrition ?"

## 🔗 URLs Importantes

- **Frontend** : http://localhost:3000
- **Backend** : http://localhost:8000
- **API Docs** : http://localhost:8000/docs
- **Fuseki** : http://localhost:3030
- **Santé API** : http://localhost:8000/health

## 🛠️ Commandes Utiles

### Tester le Backend
```bash
curl http://localhost:8000/health
```

### Tester l'API
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"question": "Quels sont les aliments ?"}'
```

### Exécuter les Tests
```bash
cd backend
python test_components.py
```

## 📚 Documentation par Fichier

| Fichier | Contenu |
|---------|---------|
| `backend/main.py` | API FastAPI, endpoints |
| `backend/config.py` | Variables de configuration |
| `backend/services/sparql_converter.py` | Logique de conversion NL→SPARQL |
| `backend/services/fuseki_client.py` | Communication avec Fuseki |
| `frontend/src/App.js` | Logique principale React |
| `frontend/src/components/QueryInput.js` | Formulaires et saisie |
| `frontend/src/components/ResultsDisplay.js` | Affichage des résultats |

## 🎨 Caractéristiques de l'Interface

- ✅ Design moderne avec gradient violet/bleu
- ✅ Responsive (mobile-friendly)
- ✅ États de chargement animés
- ✅ Gestion des erreurs
- ✅ Boutons d'exemples de questions
- ✅ Affichage des résultats en tableau
- ✅ Onglets (Résultats / Requête SPARQL)
- ✅ Extraction intelligente des noms d'URI

## 🔐 Configuration Requise

### Backend
- Python 3.9+
- Pip
- Virtual environment

### Frontend
- Node.js 16+
- npm

### Infrastructure
- Apache Fuseki 4.x+
- Java JDK
- Votre fichier .owl

## ✅ Vérification de l'Installation

1. **Fuseki** : http://localhost:3030 → Doit afficher l'interface
2. **Backend** : http://localhost:8000 → `{"message": "Nutrition and Well-being Semantic API"}`
3. **Frontend** : http://localhost:3000 → Interface de recherche
4. **Santé** : http://localhost:8000/health → Status complet

## 📞 Support

Pour toute question :
1. Consultez la documentation correspondante ci-dessus
2. Vérifiez les exemples dans `SPARQL_EXAMPLES.md`
3. Testez avec `backend/test_components.py`

---

**🎉 Bon développement !**



