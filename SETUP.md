# 🚀 Guide de Configuration Rapide

## Prérequis

- **Python 3.9+** 
- **Node.js 16+** 
- **Java JDK** (pour Fuseki)
- **Apache Fuseki 4.x+**

## Étape 1 : Installation de Fuseki

1. Téléchargez Fuseki depuis [apache.org](https://jena.apache.org/download/)
2. Extrayez dans un dossier (ex: `C:\fuseki` ou `~/fuseki`)
3. Lancez Fuseki : 
   ```bash
   java -jar fuseki-server.jar
   ```
4. Accédez à http://localhost:3030

## Étape 2 : Charger l'Ontologie dans Fuseki

1. Ouvrez http://localhost:3030 dans votre navigateur
2. Cliquez sur "Add a new dataset or assembly"
3. Créez un dataset nommé `nutrition`
4. Dans l'onglet "manage datasets", cliquez sur `nutrition`
5. Utilisez "upload" pour charger votre fichier `.owl`
6. Vérifiez que l'ontologie est bien chargée

## Étape 3 : Configuration du Backend

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate

pip install -r requirements.txt
```

## Étape 4 : Configuration du Frontend

```bash
cd frontend
npm install
```

## Étape 5 : Démarrer l'Application

### Option A : Utiliser les scripts batch (Windows)

**Terminal 1** - Fuseki:
```bash
java -jar fuseki-server.jar
```

**Terminal 2** - Backend:
```bash
start_backend.bat
```

**Terminal 3** - Frontend:
```bash
start_frontend.bat
```

### Option B : Lancer manuellement

**Terminal 1** - Fuseki:
```bash
cd fuseki
java -jar fuseki-server.jar
```

**Terminal 2** - Backend:
```bash
cd backend
venv\Scripts\activate  # Windows
# ou source venv/bin/activate  # Mac/Linux
uvicorn main:app --reload
```

**Terminal 3** - Frontend:
```bash
cd frontend
npm start
```

## Étape 6 : Vérifier l'Installation

1. **Backend** : http://localhost:8000
2. **Frontend** : http://localhost:3000
3. **Fuseki** : http://localhost:3030

### Tester le Backend

```bash
curl http://localhost:8000/
curl http://localhost:8000/health
```

### Tester avec une requête

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"question": "Quels sont les aliments ?"}'
```

## Problèmes Courants

### Fuseki ne démarre pas
- Vérifiez que Java est installé : `java -version`
- Vérifiez que le port 3030 est libre

### Backend ne se connecte pas à Fuseki
- Vérifiez que Fuseki est en cours d'exécution
- Vérifiez que le dataset `nutrition` existe
- Vérifiez l'endpoint dans `backend/config.py`

### Gemini API échoue
- Vérifiez votre clé API dans `config.py`
- Obtenez une clé sur https://makersuite.google.com/app/apikey

### Frontend ne charge pas
- Vérifiez que le backend est en cours d'exécution
- Vérifiez la console du navigateur pour les erreurs
- Vérifiez que le port 3000 est libre

## Structure de l'Ontologie Attendu

Votre ontologie doit contenir ces classes :
- `Allergy`
- `Diet`
- `Disease`
- `Food`
- `FoodPreference`
- `Nutrient`
- `NutritionalProfile`
- `Person`
- `PhysicalActivity`
- `PhysicalGoal`
- `Recipe`
- `Sleep`
- `TroubleSommeil`

## Exemples de Questions

- "Quels sont les aliments riches en protéines ?"
- "Quels aliments sont adaptés pour une allergie aux noix ?"
- "Que recommander pour un régime végétarien ?"
- "Quels nutriments sont essentiels pour la croissance ?"
- "Quels aliments éviter pour le diabète ?"

## Support

Pour plus d'informations, consultez le README.md principal.



