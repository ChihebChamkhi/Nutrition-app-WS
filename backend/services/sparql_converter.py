"""
SPARQL Query Converter using Google Gemini AI.

This module converts natural language questions in French to SPARQL queries
using Google's Gemini AI model.
"""

try:
    import google.generativeai as genai
except ImportError:
    print("⚠️  Warning: google-generativeai not installed. Install with: pip install google-generativeai")
    genai = None

import logging
from typing import Optional
import asyncio
from concurrent.futures import ThreadPoolExecutor

logger = logging.getLogger(__name__)


class SPARQLConverter:
    """Converts natural language questions to SPARQL queries using Gemini AI."""
    
    def __init__(self, api_key: str):
        """
        Initialize the SPARQL converter with Gemini API key.
        
        Args:
            api_key: Google Gemini API key
        """
        if genai is None:
            raise ImportError("google-generativeai package is required. Install with: pip install google-generativeai")
        
        genai.configure(api_key=api_key)
        # Use gemini-2.5-flash for stable performance
        self.model = genai.GenerativeModel('gemini-2.5-flash')
        self.executor = ThreadPoolExecutor(max_workers=1)
        logger.info("SPARQLConverter initialized with Gemini API")
    
    async def convert_to_sparql(self, natural_language_query: str) -> str:
        """
        Convert a natural language question to SPARQL query.
        
        Args:
            natural_language_query: User's question in French
            
        Returns:
            Generated SPARQL query string
        """
        prompt = self._create_prompt(natural_language_query)
        
        try:
            # Run the synchronous Gemini API call in a thread pool
            loop = asyncio.get_event_loop()
            response = await loop.run_in_executor(
                self.executor,
                lambda: self.model.generate_content(prompt)
            )
            
            sparql_query = response.text.strip()
            
            # Extract SPARQL query from response (handle markdown formatting)
            sparql_query = self._extract_sparql_query(sparql_query)
            
            logger.info(f"Successfully converted to SPARQL: {sparql_query}")
            return sparql_query
            
        except Exception as e:
            logger.error(f"Error converting to SPARQL: {str(e)}")
            raise ValueError(f"Failed to convert query to SPARQL: {str(e)}")
    
    def _create_prompt(self, query: str) -> str:
        """
        Create a prompt for Gemini AI to convert natural language to SPARQL.
        
        Args:
            query: User's natural language question
            
        Returns:
            Complete prompt string
        """
        prompt = f"""Convert this question to SPARQL query for nutrition ontology.

Available properties (use nutrition: prefix):
- nom (name)
- calories (calories)
- contientNutriment (contains nutrient)
- recommandePour (recommended for)
- deconseilleePour (not recommended for)

Example query:
PREFIX nutrition: <http://www.semanticweb.org/ontologies/nutrition#>
SELECT ?food ?name WHERE {{ ?food nutrition:nom ?name }} LIMIT 10

Question: {query}

Return ONLY the SPARQL query, no explanations:"""
        
        return prompt
    
    def _extract_sparql_query(self, response: str) -> str:
        """
        Extract SPARQL query from Gemini's response (removes markdown if present).
        
        Args:
            response: Gemini's response text
            
        Returns:
            Clean SPARQL query string
        """
        # Remove markdown code blocks if present
        if "```sparql" in response:
            response = response.split("```sparql")[1].split("```")[0].strip()
        elif "```" in response:
            response = response.split("```")[1].split("```")[0].strip()
        
        # Remove any leading/trailing whitespace or quotes
        response = response.strip().strip('"').strip("'")
        
        # Log the extracted query for debugging
        logger.info(f"Extracted SPARQL query: {repr(response)}")
        
        return response


async def test_converter():
    """Test function to verify SPARQL conversion."""
    import asyncio
    from config import settings
    
    converter = SPARQLConverter(api_key=settings.GEMINI_API_KEY)
    test_query = "Quels sont les aliments riches en protéines ?"
    sparql = await converter.convert_to_sparql(test_query)
    print(f"Generated SPARQL: {sparql}")


if __name__ == "__main__":
    import asyncio
    asyncio.run(test_converter())

