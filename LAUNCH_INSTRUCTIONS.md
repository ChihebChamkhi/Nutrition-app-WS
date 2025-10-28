# 🚀 Instructions de Lancement

## ✅ Fuseki est déjà lancé

## 1️⃣ Backend (Déjà lancé)
Le backend est en cours d'exécution sur **http://localhost:8000**

## 2️⃣ Lancer le Frontend

### Option A : Utiliser le script batch
```bash
cd c:\nutritionApp
start_frontend.bat
```

### Option B : Lancer manuellement
```bash
cd c:\nutritionApp\frontend
npm start
```

## 🌐 Accès aux Services

- **Frontend** : http://localhost:3000
- **Backend API** : http://localhost:8000
- **API Docs** : http://localhost:8000/docs
- **Santé** : http://localhost:8000/health
- **Fuseki** : http://localhost:3030

## ✅ Vérification

1. Ouvrez http://localhost:3000 dans votre navigateur
2. Vous devriez voir l'interface de recherche
3. Testez avec : "Quels sont les aliments ?"

## ⚠️ Si le Port 3000 est déjà utilisé

React vous demandera d'utiliser un autre port (ex: 3001).
Acceptez ou modifiez dans `frontend/package.json` :

```json
"scripts": {
  "start": "PORT=3001 react-scripts start"
}
```

## 🎯 Questions d'Exemple

1. "Quels sont les aliments ?"
2. "Quels aliments sont riches en protéines ?"
3. "Quels aliments sont adaptés pour une allergie aux noix ?"



