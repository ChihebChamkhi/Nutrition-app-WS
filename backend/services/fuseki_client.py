"""
Fuseki SPARQL Client.

This module handles communication with Apache Fuseki SPARQL endpoint.
"""

import httpx
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)


class FusekiClient:
    """Client for executing SPARQL queries on Fuseki server."""
    
    def __init__(self, endpoint: str):
        """
        Initialize Fuseki client.
        
        Args:
            endpoint: Fuseki SPARQL endpoint URL
        """
        self.endpoint = endpoint
        logger.info(f"FusekiClient initialized with endpoint: {endpoint}")
    
    async def execute_query(self, sparql_query: str) -> Dict[str, Any]:
        """
        Execute a SPARQL query on Fuseki and return results.
        
        Args:
            sparql_query: SPARQL query string
            
        Returns:
            Dictionary containing query results in JSON format
        """
        try:
            # Prepare request to Fuseki using GET method
            headers = {
                "Accept": "application/sparql-results+json"
            }
            
            async with httpx.AsyncClient(timeout=15.0) as client:
                response = await client.get(
                    self.endpoint,
                    headers=headers,
                    params={"query": sparql_query}
                )
                response.raise_for_status()
                
                results = response.json()
                logger.info(f"Query executed successfully")
                return results
                
        except httpx.HTTPStatusError as e:
            error_text = e.response.text
            logger.error(f"HTTP error {e.response.status_code} executing query")
            logger.error(f"Error response: {error_text}")
            logger.error(f"Query that failed:\n{sparql_query}")
            raise ValueError(f"Fuseki query failed (HTTP {e.response.status_code}): {error_text}")
        except httpx.RequestError as e:
            logger.error(f"Request error: {str(e)}")
            raise ValueError(f"Could not connect to Fuseki server: {str(e)}")
        except Exception as e:
            logger.error(f"Unexpected error: {str(e)}")
            raise ValueError(f"Unexpected error executing query: {str(e)}")
    
    async def execute_update(self, sparql_update: str) -> bool:
        """
        Execute a SPARQL UPDATE query on Fuseki.
        
        Args:
            sparql_update: SPARQL UPDATE query string
            
        Returns:
            True if update was successful
        """
        try:
            update_endpoint = self.endpoint.replace("/sparql", "/update")
            
            headers = {
                "Content-Type": "application/sparql-update"
            }
            
            async with httpx.AsyncClient(timeout=15.0) as client:
                response = await client.post(
                    update_endpoint,
                    headers=headers,
                    content=sparql_update
                )
                response.raise_for_status()
                
                logger.info("Update executed successfully")
                return True
                
        except Exception as e:
            logger.error(f"Error executing update: {str(e)}")
            raise ValueError(f"Update failed: {str(e)}")


async def test_fuseki():
    """Test function to verify Fuseki connection."""
    from config import settings
    
    client = FusekiClient(endpoint=settings.FUSEKI_ENDPOINT)
    test_query = "SELECT ?s ?p ?o WHERE { ?s ?p ?o } LIMIT 5"
    results = await client.execute_query(test_query)
    print(f"Test results: {results}")


if __name__ == "__main__":
    import asyncio
    asyncio.run(test_fuseki())

