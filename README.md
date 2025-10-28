# 🥗 Nutrition & Bien-être - Système de Recherche Sémantique

Une application complète pour la recherche sémantique sur une ontologie de nutrition et bien-être, utilisant Google Gemini AI pour convertir les questions en langue naturelle en requêtes SPARQL, et Apache Fuseki pour interroger l'ontologie.

## 📋 Table des Matières

- [Architecture](#architecture)
- [Prérequis](#prérequis)
- [Installation](#installation)
- [Configuration](#configuration)
- [Exécution](#exécution)
- [Structure du Projet](#structure-du-projet)
- [Utilisation](#utilisation)
- [Exemples de Requêtes](#exemples-de-requêtes)
- [Documentation](#documentation)

> ⚡ **Démarrage Rapide** : Voir [QUICK_START.md](QUICK_START.md) pour commencer en 3 minutes
> 📖 **Documentation Complète** : Voir [INDEX.md](INDEX.md) pour tous les fichiers disponibles

## 🏗️ Architecture

```
┌──────────────┐      ┌──────────────┐      ┌──────────────┐
│   Frontend   │─────▶│    Backend   │─────▶│    Fuseki    │
│   (React)    │      │   (FastAPI)  │      │  (SPARQL)    │
└──────────────┘      └──────────────┘      └──────────────┘
                              │
                              ▼
                      ┌──────────────┐
                      │   Gemini AI  │
                      │   (Google)   │
                      └──────────────┘
```

### Composants

1. **Backend FastAPI** : API REST qui reçoit les questions en français et les convertit en SPARQL
2. **Gemini AI** : Modèle d'IA de Google pour la conversion de langage naturel en SPARQL
3. **Fuseki** : Serveur SPARQL pour interroger l'ontologie
4. **Frontend React** : Interface utilisateur moderne pour poser des questions

## 📦 Prérequis

### Logiciels requis

- **Python 3.9+**
- **Node.js 16+** et npm
- **Apache Fuseki** (version 4.x ou supérieure)
- **Protégé** (pour valider l'ontologie)
- **Java JDK** (pour Fuseki)

### Installation des dépendances système

#### Windows

1. Installez Python depuis [python.org](https://www.python.org/downloads/)
2. Installez Node.js depuis [nodejs.org](https://nodejs.org/)
3. Installez Java JDK depuis [Oracle](https://www.oracle.com/java/technologies/downloads/)

## 🚀 Installation

### 1. Télécharger et configurer Fuseki

```bash
# Télécharger Fuseki depuis https://jena.apache.org/download/
# Extraire dans un dossier (ex: C:\fuseki ou ~/fuseki)

# Démarrer Fuseki
cd fuseki
java -jar fuseki-server.jar
```

Fuseki sera accessible sur `http://localhost:3030`

### 2. Charger votre ontologie dans Fuseki

1. Ouvrez `http://localhost:3030` dans votre navigateur
2. Cliquez sur "Add a new dataset or assembly"
3. Créez un dataset nommé `nutrition`
4. Utilisez l'option "upload" pour charger votre fichier .owl

### 3. Installer les dépendances du Backend

```bash
cd nutritionApp/backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 4. Installer les dépendances du Frontend

```bash
cd nutritionApp/frontend
npm install
```

### 5. Configuration

Le fichier `backend/.env` est déjà configuré avec les valeurs par défaut.

## 🎮 Exécution

### Démarrage du système

Vous devez démarrer trois composants dans cet ordre :

#### 1. Fuseki Server (Terminal 1)

```bash
cd fuseki
java -jar fuseki-server.jar
```

Attendez que Fuseki affiche : "Server running at http://localhost:3030"

#### 2. Backend FastAPI (Terminal 2)

```bash
cd nutritionApp/backend
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

uvicorn main:app --reload
```

Le backend sera accessible sur `http://localhost:8000`

#### 3. Frontend React (Terminal 3)

```bash
cd nutritionApp/frontend
npm start
```

Le frontend sera accessible sur `http://localhost:3000`

### Vérification

1. Ouvrez votre navigateur sur `http://localhost:3000`
2. Vous devriez voir l'interface de recherche
3. Testez avec la question : "Quels sont les aliments riches en protéines ?"

## 📁 Structure du Projet

```
nutritionApp/
│
├── backend/
│   ├── main.py                 # Application FastAPI principale
│   ├── config.py               # Configuration
│   ├── requirements.txt         # Dépendances Python
│   ├── .env                    # Variables d'environnement
│   │
│   └── services/
│       ├── __init__.py
│       ├── sparql_converter.py # Conversion NL → SPARQL
│       └── fuseki_client.py    # Client Fuseki
│
├── frontend/
│   ├── public/
│   │   └── index.html
│   │
│   ├── src/
│   │   ├── index.js
│   │   ├── App.js
│   │   ├── App.css
│   │   │
│   │   └── components/
│   │       ├── Header.js
│   │       ├── QueryInput.js
│   │       └── ResultsDisplay.js
│   │
│   └── package.json
│
└── README.md
```

## 💻 Utilisation

### Interface Web

1. **Ouvrir** : `http://localhost:3000`
2. **Poser une question** en français dans le champ de texte
3. **Cliquer** sur "Rechercher" ou appuyer sur Entrée
4. **Consulter** les résultats dans l'onglet "Résultats"
5. **Voir** la requête SPARQL générée dans l'onglet "Requête SPARQL"

### Exemples de Questions

- "Quels aliments sont adaptés pour une allergie aux noix ?"
- "Que recommander pour un régime végétarien ?"
- "Quels nutriments sont essentiels pour la croissance ?"
- "Quels aliments riches en protéines pour sportifs ?"
- "Comment gérer l'intolérance au lactose ?"

### API REST

#### POST /query

Interroger l'API avec cURL :

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"question": "Quels sont les aliments riches en protéines ?"}'
```

## 🔍 Exemples de Requêtes SPARQL

### Requête 1 : Aliments riches en protéines

```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT ?aliment ?nom ?protein
WHERE {
  ?aliment a nutrition:Food .
  ?aliment nutrition:hasName ?nom .
  ?aliment nutrition:hasProtein ?protein .
  FILTER (?protein >= 20)
}
ORDER BY DESC(?protein)
LIMIT 10
```

### Requête 2 : Allergies et aliments adaptés

```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT ?person ?allergie ?alimentAdapte
WHERE {
  ?person a nutrition:Person .
  ?person nutrition:hasAllergy ?allergie .
  ?alimentAdapte a nutrition:Food .
  ?alimentAdapte nutrition:notContains ?allergie .
}
```

## 🧪 Tests

### Tester le Backend

```bash
cd nutritionApp/backend
python test_components.py
```

### Tester l'API

Utiliser le endpoint de santé :

```bash
curl http://localhost:8000/health
```

## 📚 Documentation

### Fichiers de Documentation Disponibles

- **[QUICK_START.md](QUICK_START.md)** - Démarrage rapide en 3 minutes
- **[SETUP.md](SETUP.md)** - Guide d'installation détaillé
- **[PROJECT_STATUS.md](PROJECT_STATUS.md)** - État actuel et fonctionnalités
- **[SPARQL_EXAMPLES.md](SPARQL_EXAMPLES.md)** - Exemples de requêtes pour toutes les classes
- **[INDEX.md](INDEX.md)** - Index complet de tous les fichiers
- **[backend/examples/example_queries.md](backend/examples/example_queries.md)** - Requêtes SPARQL

### Structure de l'Ontologie

Le système supporte ces classes :
- ✅ **Allergy** - Allergies alimentaires
- ✅ **Diet** - Régimes alimentaires
- ✅ **Disease** - Maladies nutritionnelles
- ✅ **Food** - Aliments
- ✅ **FoodPreference** - Préférences alimentaires
- ✅ **Nutrient** - Nutriments
- ✅ **NutritionalProfile** - Profils nutritionnels
- ✅ **Person** - Personnes
- ✅ **PhysicalActivity** - Activités physiques
- ✅ **PhysicalGoal** - Objectifs physiques
- ✅ **Recipe** - Recettes
- ✅ **Sleep** - Sommeil
- ✅ **TroubleSommeil** - Troubles du sommeil

Voir [SPARQL_EXAMPLES.md](SPARQL_EXAMPLES.md) pour des exemples complets de requêtes utilisant toutes ces classes.

## 📚 Technologies Utilisées

- **FastAPI** : Framework web moderne pour Python
- **React** : Bibliothèque JavaScript pour l'interface utilisateur
- **Google Gemini AI** : Modèle d'IA pour la conversion de texte
- **Apache Fuseki** : Serveur SPARQL
- **SPARQL** : Langage de requête pour les données RDF

---

**Emplacement du projet :** `C:\Users\Chiheb\nutritionApp`

**Bon développement ! 🚀**

