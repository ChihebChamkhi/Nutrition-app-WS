# Exemples de Requêtes SPARQL pour l'Ontologie de Nutrition

Ce fichier contient des exemples de requêtes SPARQL pour toutes les classes de l'ontologie de nutrition.

## Préfixes Communs

```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
```

## Exemple 1 : Lister tous les aliments disponibles

```sparql
SELECT ?food ?name
WHERE {
  ?food a nutrition:Food .
  ?food nutrition:hasName ?name .
}
ORDER BY ?name
LIMIT 10
```

## Exemple 2 : Trouver les aliments riches en protéines

```sparql
SELECT ?food ?name ?protein
WHERE {
  ?food a nutrition:Food .
  ?food nutrition:hasName ?name .
  ?food nutrition:hasProtein ?protein .
  FILTER (?protein >= 20)
}
ORDER BY DESC(?protein)
LIMIT 10
```

## Exemple 3 : Personnes avec leurs allergies

```sparql
SELECT ?person ?personName ?allergy ?allergyName
WHERE {
  ?person a nutrition:Person .
  ?person nutrition:hasName ?personName .
  ?person nutrition:hasAllergy ?allergy .
  ?allergy a nutrition:Allergy .
  ?allergy nutrition:hasName ?allergyName .
}
```

## Exemple 4 : Trouver un régime spécifique et ses recommandations

```sparql
SELECT ?diet ?dietName ?description
WHERE {
  ?diet a nutrition:Diet .
  ?diet nutrition:hasName ?dietName .
  OPTIONAL {
    ?diet nutrition:hasDescription ?description .
  }
  FILTER (regex(?dietName, "végétarien", "i"))
}
```

## Exemple 5 : Aliments adaptés pour un régime végétarien

```sparql
SELECT DISTINCT ?food ?foodName
WHERE {
  ?diet a nutrition:Diet .
  ?diet nutrition:hasName "Végétarien" .
  ?diet nutrition:allows ?food .
  ?food a nutrition:Food .
  ?food nutrition:hasName ?foodName .
}
LIMIT 20
```

## Exemple 6 : Nutriments essentiels et leurs sources

```sparql
SELECT ?nutrient ?nutrientName ?food ?foodName ?amount
WHERE {
  ?nutrient a nutrition:Nutrient .
  ?nutrient nutrition:hasName ?nutrientName .
  ?food a nutrition:Food .
  ?food nutrition:hasName ?foodName .
  ?food nutrition:containsNutrient ?nutrient .
  ?food nutrition:hasNutrientAmount ?amount .
  FILTER (?amount > 10)
}
LIMIT 20
```

## Exemple 7 : Profils nutritionnels des personnes

```sparql
SELECT ?person ?personName ?profile ?calories ?protein ?carbs ?fat
WHERE {
  ?person a nutrition:Person .
  ?person nutrition:hasName ?personName .
  ?person nutrition:hasNutritionalProfile ?profile .
  ?profile a nutrition:NutritionalProfile .
  OPTIONAL { ?profile nutrition:hasDailyCalories ?calories . }
  OPTIONAL { ?profile nutrition:hasDailyProtein ?protein . }
  OPTIONAL { ?profile nutrition:hasDailyCarbs ?carbs . }
  OPTIONAL { ?profile nutrition:hasDailyFat ?fat . }
}
```

## Exemple 8 : Recommandations de recettes basées sur un régime

```sparql
SELECT ?recipe ?recipeName ?diet ?dietName ?instructions
WHERE {
  ?recipe a nutrition:Recipe .
  ?recipe nutrition:hasName ?recipeName .
  ?recipe nutrition:suitableForDiet ?diet .
  ?diet nutrition:hasName ?dietName .
  OPTIONAL {
    ?recipe nutrition:hasInstructions ?instructions .
  }
}
LIMIT 10
```

## Exemple 9 : Personnes ayant des troubles du sommeil

```sparql
SELECT ?person ?personName ?sleepIssue ?issueDescription
WHERE {
  ?person a nutrition:Person .
  ?person nutrition:hasName ?personName .
  ?person nutrition:hasSleepIssue ?sleepIssue .
  ?sleepIssue a nutrition:TroubleSommeil .
  OPTIONAL {
    ?sleepIssue nutrition:hasDescription ?issueDescription .
  }
}
```

## Exemple 10 : Activités physiques et objectifs de santé

```sparql
SELECT ?person ?personName ?activity ?activityName ?goal ?goalName
WHERE {
  ?person a nutrition:Person .
  ?person nutrition:hasName ?personName .
  OPTIONAL {
    ?person nutrition:hasPhysicalActivity ?activity .
    ?activity a nutrition:PhysicalActivity .
    ?activity nutrition:hasName ?activityName .
  }
  OPTIONAL {
    ?person nutrition:hasPhysicalGoal ?goal .
    ?goal a nutrition:PhysicalGoal .
    ?goal nutrition:hasName ?goalName .
  }
}
```

## Exemple 11 : Préférences alimentaires des personnes

```sparql
SELECT ?person ?personName ?preference ?preferenceName
WHERE {
  ?person a nutrition:Person .
  ?person nutrition:hasName ?personName .
  ?person nutrition:hasFoodPreference ?preference .
  ?preference a nutrition:FoodPreference .
  ?preference nutrition:hasName ?preferenceName .
}
ORDER BY ?personName
```

## Exemple 12 : Recommandations alimentaires basées sur maladie

```sparql
SELECT ?disease ?diseaseName ?recommendedFood ?foodName ?avoidFood ?avoidFoodName
WHERE {
  ?disease a nutrition:Disease .
  ?disease nutrition:hasName ?diseaseName .
  OPTIONAL {
    ?disease nutrition:recommendsFood ?recommendedFood .
    ?recommendedFood nutrition:hasName ?foodName .
  }
  OPTIONAL {
    ?disease nutrition:recommendsAvoiding ?avoidFood .
    ?avoidFood nutrition:hasName ?avoidFoodName .
  }
}
```

## Exemple 13 : Aliments à éviter pour une allergie spécifique

```sparql
SELECT ?allergy ?allergyName ?food ?foodName
WHERE {
  ?allergy a nutrition:Allergy .
  ?allergy nutrition:hasName ?allergyName .
  ?food a nutrition:Food .
  ?food nutrition:hasName ?foodName .
  ?food nutrition:containsAllergen ?allergy .
}
ORDER BY ?allergyName
```

## Exemple 14 : Rôle du sommeil dans la nutrition

```sparql
SELECT ?person ?personName ?sleep ?sleepDuration ?sleepQuality
WHERE {
  ?person a nutrition:Person .
  ?person nutrition:hasName ?personName .
  ?person nutrition:hasSleep ?sleep .
  ?sleep a nutrition:Sleep .
  OPTIONAL { ?sleep nutrition:hasDuration ?sleepDuration . }
  OPTIONAL { ?sleep nutrition:hasQuality ?sleepQuality . }
}
```

## Exemple 15 : Recommandations complètes pour une personne

```sparql
SELECT ?person ?personName ?diet ?dietName ?allergy ?allergyName ?goal ?goalName
WHERE {
  ?person a nutrition:Person .
  ?person nutrition:hasName ?personName .
  OPTIONAL {
    ?person nutrition:hasDiet ?diet .
    ?diet nutrition:hasName ?dietName .
  }
  OPTIONAL {
    ?person nutrition:hasAllergy ?allergy .
    ?allergy nutrition:hasName ?allergyName .
  }
  OPTIONAL {
    ?person nutrition:hasPhysicalGoal ?goal .
    ?goal nutrition:hasName ?goalName .
  }
}
FILTER (regex(?personName, "Alice", "i"))
```

## Exemple 16 : Aliments riches en fibres

```sparql
SELECT ?food ?name ?fiber
WHERE {
  ?food a nutrition:Food .
  ?food nutrition:hasName ?name .
  ?food nutrition:hasFiber ?fiber .
  FILTER (?fiber >= 5)
}
ORDER BY DESC(?fiber)
LIMIT 15
```

## Exemple 17 : Recherche d'aliments par nutriment

```sparql
SELECT ?food ?foodName ?nutrient ?nutrientName ?amount
WHERE {
  ?food a nutrition:Food .
  ?food nutrition:hasName ?foodName .
  ?nutrient a nutrition:Nutrient .
  ?nutrient nutrition:hasName ?nutrientName .
  ?food nutrition:containsNutrient ?nutrient .
  ?food nutrition:hasNutrientAmount ?amount .
  FILTER (regex(?nutrientName, "vitamine C", "i"))
}
ORDER BY DESC(?amount)
LIMIT 10
```

## Exemple 18 : Relations entre maladies et régimes

```sparql
SELECT ?disease ?diseaseName ?recommendedDiet ?dietName
WHERE {
  ?disease a nutrition:Disease .
  ?disease nutrition:hasName ?diseaseName .
  ?disease nutrition:recommendsDiet ?recommendedDiet .
  ?recommendedDiet nutrition:hasName ?dietName .
}
```

## Conseils d'Utilisation

1. **Tester les requêtes** : Commencez par des requêtes simples comme SELECT ?s WHERE { ?s ?p ?o } LIMIT 5
2. **Ajouter des filtres** : Utilisez FILTER pour affiner vos recherches
3. **Utiliser OPTIONAL** : Pour les propriétés qui peuvent être absentes
4. **Limiter les résultats** : Toujours utiliser LIMIT pour éviter des résultats trop longs
5. **Ordonner** : Utilisez ORDER BY pour trier les résultats
