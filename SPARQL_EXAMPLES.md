# Exemples de Requêtes SPARQL pour l'Ontologie de Nutrition

Ce fichier contient des exemples de requêtes SPARQL prêtes à utiliser avec toutes les classes de votre ontologie.

## Préfixes

```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
```

## Exemple Complet - Recherche Recommandations Personnalisées

Cette requête montre toutes les classes : Person, Allergy, Diet, Food, Nutrient, Recipe, PhysicalGoal, PhysicalActivity, Sleep, TroubleSommeil, Disease, NutritionalProfile, FoodPreference

```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>

SELECT ?person ?personName ?allergy ?allergyName ?diet ?dietName ?preference ?preferenceName ?goal ?goalName ?activity ?activityName ?disease ?diseaseName ?sleep ?sleepDuration ?trouble ?troubleDescription
WHERE {
  ?person a nutrition:Person .
  ?person nutrition:hasName ?personName .
  
  # Allergies
  OPTIONAL {
    ?person nutrition:hasAllergy ?allergy .
    ?allergy a nutrition:Allergy .
    ?allergy nutrition:hasName ?allergyName .
  }
  
  # Régime alimentaire
  OPTIONAL {
    ?person nutrition:hasDiet ?diet .
    ?diet a nutrition:Diet .
    ?diet nutrition:hasName ?dietName .
  }
  
  # Préférences alimentaires
  OPTIONAL {
    ?person nutrition:hasFoodPreference ?preference .
    ?preference a nutrition:FoodPreference .
    ?preference nutrition:hasName ?preferenceName .
  }
  
  # Objectifs physiques
  OPTIONAL {
    ?person nutrition:hasPhysicalGoal ?goal .
    ?goal a nutrition:PhysicalGoal .
    ?goal nutrition:hasName ?goalName .
  }
  
  # Activités physiques
  OPTIONAL {
    ?person nutrition:hasPhysicalActivity ?activity .
    ?activity a nutrition:PhysicalActivity .
    ?activity nutrition:hasName ?activityName .
  }
  
  # Maladies
  OPTIONAL {
    ?person nutrition:hasDisease ?disease .
    ?disease a nutrition:Disease .
    ?disease nutrition:hasName ?diseaseName .
  }
  
  # Sommeil
  OPTIONAL {
    ?person nutrition:hasSleep ?sleep .
    ?sleep a nutrition:Sleep .
    ?sleep nutrition:hasDuration ?sleepDuration .
  }
  
  # Troubles du sommeil
  OPTIONAL {
    ?person nutrition:hasSleepIssue ?trouble .
    ?trouble a nutrition:TroubleSommeil .
    ?trouble nutrition:hasDescription ?troubleDescription .
  }
}
LIMIT 10
```

## Aliments Recommandés par Régime

```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT ?diet ?dietName ?food ?foodName ?calories ?protein ?carbs ?fat
WHERE {
  ?diet a nutrition:Diet .
  ?diet nutrition:hasName ?dietName .
  ?diet nutrition:recommends ?food .
  ?food a nutrition:Food .
  ?food nutrition:hasName ?foodName .
  
  OPTIONAL { ?food nutrition:hasCalories ?calories . }
  OPTIONAL { ?food nutrition:hasProtein ?protein . }
  OPTIONAL { ?food nutrition:hasCarbohydrates ?carbs . }
  OPTIONAL { ?food nutrition:hasFat ?fat . }
}
ORDER BY ?dietName ?foodName
LIMIT 30
```

## Recettes Adaptées pour un Régime avec Allergies

```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT ?recipe ?recipeName ?diet ?dietName ?allergy ?allergyName ?instructions
WHERE {
  ?person a nutrition:Person .
  ?person nutrition:hasDiet ?diet .
  ?diet a nutrition:Diet .
  ?diet nutrition:hasName ?dietName .
  
  ?person nutrition:hasAllergy ?allergy .
  ?allergy a nutrition:Allergy .
  ?allergy nutrition:hasName ?allergyName .
  
  ?recipe a nutrition:Recipe .
  ?recipe nutrition:hasName ?recipeName .
  ?recipe nutrition:suitableForDiet ?diet .
  ?recipe nutrition:freeFromAllergen ?allergy .
  
  OPTIONAL {
    ?recipe nutrition:hasInstructions ?instructions .
  }
}
LIMIT 15
```

## Profil Nutritionnel Complet

```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT ?person ?personName ?profile ?dailyCalories ?dailyProtein ?dailyCarbs ?dailyFat ?recommendedWater
WHERE {
  ?person a nutrition:Person .
  ?person nutrition:hasName ?personName .
  ?person nutrition:hasNutritionalProfile ?profile .
  ?profile a nutrition:NutritionalProfile .
  
  OPTIONAL { ?profile nutrition:hasDailyCalories ?dailyCalories . }
  OPTIONAL { ?profile nutrition:hasDailyProtein ?dailyProtein . }
  OPTIONAL { ?profile nutrition:hasDailyCarbs ?dailyCarbs . }
  OPTIONAL { ?profile nutrition:hasDailyFat ?dailyFat . }
  OPTIONAL { ?profile nutrition:recommendsWaterIntake ?recommendedWater . }
}
ORDER BY ?personName
```

## Nutriments et Leurs Sources

```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT ?nutrient ?nutrientName ?food ?foodName ?amount ?unit
WHERE {
  ?nutrient a nutrition:Nutrient .
  ?nutrient nutrition:hasName ?nutrientName .
  
  ?food a nutrition:Food .
  ?food nutrition:hasName ?foodName .
  ?food nutrition:containsNutrient ?nutrient .
  ?food nutrition:hasNutrientAmount ?amount .
  OPTIONAL { ?food nutrition:hasUnit ?unit . }
  
  FILTER (?amount > 10)
}
ORDER BY ?nutrientName DESC(?amount)
LIMIT 50
```

## Recommandations selon Maladie

```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT ?disease ?diseaseName ?food ?foodName ?reason
WHERE {
  ?disease a nutrition:Disease .
  ?disease nutrition:hasName ?diseaseName .
  ?disease nutrition:recommendsFood ?food .
  ?food a nutrition:Food .
  ?food nutrition:hasName ?foodName .
  
  OPTIONAL {
    ?disease nutrition:recommendationReason ?reason .
  }
}
ORDER BY ?diseaseName
LIMIT 30
```

## Trouver des Recettes selon l'Objectif Physique

```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT ?goal ?goalName ?recipe ?recipeName ?calories ?protein
WHERE {
  ?person a nutrition:Person .
  ?person nutrition:hasPhysicalGoal ?goal .
  ?goal a nutrition:PhysicalGoal .
  ?goal nutrition:hasName ?goalName .
  
  ?recipe a nutrition:Recipe .
  ?recipe nutrition:hasName ?recipeName .
  ?recipe nutrition:suitableForGoal ?goal .
  
  OPTIONAL { ?recipe nutrition:hasCalories ?calories . }
  OPTIONAL { ?recipe nutrition:hasProtein ?protein . }
}
ORDER BY ?goalName ?calories
LIMIT 20
```

## Sommeil et Nutrition

```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT ?person ?personName ?sleep ?duration ?quality ?trouble ?troubleDescription ?recommendation
WHERE {
  ?person a nutrition:Person .
  ?person nutrition:hasName ?personName .
  
  ?person nutrition:hasSleep ?sleep .
  ?sleep a nutrition:Sleep .
  OPTIONAL { ?sleep nutrition:hasDuration ?duration . }
  OPTIONAL { ?sleep nutrition:hasQuality ?quality . }
  
  OPTIONAL {
    ?person nutrition:hasSleepIssue ?trouble .
    ?trouble a nutrition:TroubleSommeil .
    ?trouble nutrition:hasDescription ?troubleDescription .
    ?trouble nutrition:recommendsNutrition ?recommendation .
  }
}
LIMIT 15
```

## Aliments à Éviter pour Allergies Multiples

```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT ?person ?personName ?food ?foodName ?allergy ?allergyName
WHERE {
  ?person a nutrition:Person .
  ?person nutrition:hasName ?personName .
  ?person nutrition:hasAllergy ?allergy .
  ?allergy a nutrition:Allergy .
  ?allergy nutrition:hasName ?allergyName .
  
  ?food a nutrition:Food .
  ?food nutrition:hasName ?foodName .
  ?food nutrition:containsAllergen ?allergy .
}
ORDER BY ?personName ?allergyName
LIMIT 50
```

## Aliments Riches en Protéines (pour Objectif Sportif)

```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT ?food ?foodName ?protein ?calories ?nutrient ?nutrientName
WHERE {
  ?food a nutrition:Food .
  ?food nutrition:hasName ?foodName .
  ?food nutrition:hasProtein ?protein .
  ?food nutrition:hasCalories ?calories .
  
  ?food nutrition:containsNutrient ?nutrient .
  ?nutrient a nutrition:Nutrient .
  ?nutrient nutrition:hasName ?nutrientName .
  
  FILTER (?protein >= 15)
}
ORDER BY DESC(?protein)
LIMIT 20
```

## Test Simple - Tout Lister

```sparql
SELECT DISTINCT ?class ?instance
WHERE {
  ?instance a ?class .
  FILTER (STRSTARTS(STR(?class), "http://www.semanticweb.org/ontologies/nutrition#"))
}
LIMIT 100
```

## Comment Utiliser ces Requêtes

1. **Dans Fuseki** : Collez la requête dans l'interface http://localhost:3030
2. **Dans Python** : Utilisez le `FusekiClient` du backend
3. **Via l'API** : Posez une question en français dans le frontend

## Structure des Réponses SPARQL JSON

Les résultats retournent en format JSON standard SPARQL :

```json
{
  "head": { "vars": ["food", "name"] },
  "results": {
    "bindings": [
      {
        "food": { "type": "uri", "value": "http://..." },
        "name": { "type": "literal", "value": "Pomme" }
      }
    ]
  }
}
```



