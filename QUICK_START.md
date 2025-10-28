# ⚡ Démarrage Rapide - Nutrition & Bien-être

## 🎯 Accès Rapide

1. **Frontend** : http://localhost:3000
2. **Backend** : http://localhost:8000
3. **Fuseki** : http://localhost:3030

## 📋 Checklist de Démarrage

### ✅ 1. Vérifier Fuseki est lancé
```bash
# Ouvrir http://localhost:3030
# Vérifier que le dataset "nutrition" existe
```

### ✅ 2. Lancer le Backend
```bash
cd backend
venv\Scripts\activate  # Windows
uvicorn main:app --reload
```

### ✅ 3. Lancer le Frontend
```bash
cd frontend
npm start
```

## 🧪 Tests Rapides

### Test 1 : Vérifier le Backend
```
GET http://localhost:8000/health
```

### Test 2 : Poser une Question
Ouvrir http://localhost:3000 et tester avec :
- "Quels sont les aliments ?"
- "Quels aliments sont riches en protéines ?"
- "Quels aliments sont adaptés pour une allergie aux noix ?"

## 🔧 Problèmes ?

### Port 3000 utilisé ?
Modifiez dans `frontend/package.json` :
```json
"scripts": {
  "start": "PORT=3001 react-scripts start"
}
```

### Port 8000 utilisé ?
Modifiez dans `backend/main.py` :
```python
uvicorn.run(app, host="0.0.0.0", port=8001)
```

### Fuseki port 3030 utilisé ?
Changez dans `backend/config.py` :
```python
FUSEKI_ENDPOINT = "http://localhost:3031/nutrition/sparql"
```

## 📝 Exemples de Questions à Tester

1. **Simple** : "Quels sont les aliments ?"
2. **Avec filtre** : "Quels aliments sont riches en protéines ?"
3. **Allergies** : "Quels aliments sont adaptés pour une allergie aux noix ?"
4. **Régimes** : "Que recommander pour un régime végétarien ?"
5. **Nutriments** : "Quels nutriments sont essentiels pour la croissance ?"

## 🎨 Interface

L'interface permet :
- ✅ Saisir des questions en français
- ✅ Voir les résultats sous forme de tableau
- ✅ Consulter la requête SPARQL générée
- ✅ Utiliser des questions d'exemple

## 📚 Documentation Complète

- Pour l'installation détaillée : `SETUP.md`
- Pour les requêtes SPARQL : `backend/examples/example_queries.md`
- README principal : `README.md`



