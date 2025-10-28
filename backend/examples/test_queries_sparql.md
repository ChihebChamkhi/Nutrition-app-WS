# Test SPARQL Queries for Fuseki

These queries can be tested directly in the Fuseki web interface.

## Basic Test Query

**Test if data is loaded:**
```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT ?s ?p ?o 
WHERE { ?s ?p ?o } 
LIMIT 10
```

## 1. List All Foods with Their Names

**Query:**
```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT ?food ?name ?calories
WHERE {
  ?food a nutrition:Aliment .
  ?food nutrition:nom ?name .
  OPTIONAL {
    ?food nutrition:calories ?calories .
  }
}
ORDER BY ?name
LIMIT 20
```

## 2. Find Foods Suitable for Nut Allergy (excluding nuts)

**Query:**
```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT DISTINCT ?food ?name ?calories
WHERE {
  ?food a nutrition:Aliment .
  ?food nutrition:nom ?name .
  OPTIONAL {
    ?food nutrition:calories ?calories .
  }
  FILTER NOT EXISTS {
    ?food nutrition:deconseilleePour nutrition:AllergieNoix .
  }
  FILTER NOT EXISTS {
    ?food a nutrition:FruitSec .
  }
  FILTER NOT EXISTS {
    ?food a nutrition:Graine .
  }
}
ORDER BY ?name
LIMIT 20
```

## 3. Find Allergies and People Who Have Them

**Query:**
```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT ?person ?personName ?allergy ?allergyName
WHERE {
  ?person a nutrition:Personne .
  ?person nutrition:nom ?personName .
  ?person nutrition:aAllergie ?allergy .
  ?allergy a nutrition:Allergie .
  ?allergy nutrition:nom ?allergyName .
}
ORDER BY ?personName
```

## 4. Find Vegetables with Their Nutrients

**Query:**
```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT ?food ?name ?nutrient ?nutrientName
WHERE {
  ?food a nutrition:Legume .
  ?food nutrition:nom ?name .
  ?food nutrition:contientNutriment ?nutrient .
  ?nutrient a nutrition:Nutriment .
  ?nutrient nutrition:nom ?nutrientName .
}
LIMIT 20
```

## 5. Find Foods Recommended for Specific Goals

**Query:**
```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT ?food ?name ?goal
WHERE {
  ?food a nutrition:Aliment .
  ?food nutrition:nom ?name .
  ?food nutrition:recommandePour ?goal .
  FILTER (?goal = nutrition:PertePoids || ?goal = nutrition:PriseMasse || ?goal = nutrition:MaintienSante)
}
LIMIT 20
```

## 6. Find Diets and Associated Foods

**Query:**
```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT ?diet ?dietName ?food ?foodName
WHERE {
  ?diet a nutrition:RegimeAlimentaire .
  ?diet nutrition:nom ?dietName .
  ?food nutrition:faitPartieDeRegime ?diet .
  ?food nutrition:nom ?foodName .
}
ORDER BY ?dietName
LIMIT 30
```

## 7. Find People with Complete Profiles

**Query:**
```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT ?person ?name ?profile ?profileName
WHERE {
  ?person a nutrition:Personne .
  ?person nutrition:nom ?name .
  ?person nutrition:aProfil ?profile .
  ?profile a nutrition:ProfilNutritionnel .
  ?profile nutrition:nom ?profileName .
}
ORDER BY ?name
```

## 8. Find Foods Rich in Specific Nutrients (e.g., Vitamin C)

**Query:**
```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT ?food ?name ?calories
WHERE {
  ?food a nutrition:Aliment .
  ?food nutrition:nom ?name .
  ?food nutrition:contientNutriment nutrition:VitamineC .
  OPTIONAL {
    ?food nutrition:calories ?calories .
  }
}
ORDER BY ?name
LIMIT 20
```

## 9. Find Foods Suitable for Vegetarian Diet

**Query:**
```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT DISTINCT ?food ?name
WHERE {
  ?diet nutrition:nom ?dietName .
  ?food nutrition:faitPartieDeRegime ?diet .
  ?food a nutrition:Aliment .
  ?food nutrition:nom ?name .
  FILTER (regex(?dietName, "Végétarien", "i"))
}
LIMIT 20
```

## 10. Find All Diseases and Recommended Foods

**Query:**
```sparql
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>

SELECT ?disease ?diseaseName ?food ?foodName
WHERE {
  ?disease a nutrition:Maladie .
  ?disease nutrition:nom ?diseaseName .
  ?food nutrition:recommandePour ?disease .
  ?food nutrition:nom ?foodName .
}
ORDER BY ?diseaseName
LIMIT 30
```

## How to Test in Fuseki

1. **Access Fuseki Web Interface:**
   - Open: http://localhost:3030
   - Click on the "query" button next to `/nutrition_ontology`

2. **Run Query:**
   - Copy any query from above
   - Paste into the query box
   - Click "Execute Query"
   - View results below

3. **Verify Data Loading:**
   - If queries return empty results, you need to load the OWL file into Fuseki first
   - Use the "add data" button to upload the ontology file

## Quick Test Commands

**Using curl (PowerShell):**
```powershell
$query = "PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#> SELECT ?s ?p ?o WHERE { ?s ?p ?o } LIMIT 5"
curl -G "http://localhost:3030/nutrition_ontology/sparql" --data-urlencode "query=$query"
```

**Check if Fuseki is running:**
```powershell
curl http://localhost:3030/
```


