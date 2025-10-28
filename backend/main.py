"""
Main FastAPI application for Nutrition and Well-being Semantic Search System.

This application receives natural language questions in French, converts them to SPARQL
queries using Google Gemini AI, queries a Fuseki SPARQL endpoint, and returns JSON results.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import httpx
import logging
from typing import Dict, Any

from services.sparql_converter import SPARQLConverter
from services.fuseki_client import FusekiClient
from config import settings

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI application
app = FastAPI(
    title="Nutrition and Well-being Semantic API",
    description="API for semantic search on nutrition ontology using Gemini AI and Fuseki",
    version="1.0.0"
)

# Configure CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
sparql_converter = SPARQLConverter(api_key=settings.GEMINI_API_KEY)
# Force the correct endpoint
fuseki_client = FusekiClient(endpoint="http://localhost:3030/nutrition_ontology/sparql")

# Log the endpoint being used
logger.info(f"Fuseki endpoint configured: http://localhost:3030/nutrition_ontology/sparql")


class QuestionRequest(BaseModel):
    """Request model for natural language questions."""
    question: str


class SPARQLQueryResponse(BaseModel):
    """Response model for SPARQL query results."""
    sparql_query: str
    results: Dict[str, Any]
    status: str


@app.get("/")
async def root():
    """Root endpoint to verify API is running."""
    return {
        "message": "Nutrition and Well-being Semantic API",
        "status": "running",
        "version": "1.0.0"
    }


@app.post("/query", response_model=SPARQLQueryResponse)
async def process_query(request: QuestionRequest):
    """
    Process a natural language question and return SPARQL results.
    
    Args:
        request: QuestionRequest containing the user's question in French
        
    Returns:
        SPARQLQueryResponse containing the generated SPARQL query and results
    """
    try:
        logger.info(f"Received question: {request.question}")
        
        # Step 1: Convert natural language to SPARQL using Gemini AI
        sparql_query = await sparql_converter.convert_to_sparql(request.question)
        logger.info(f"Generated SPARQL query:\n{sparql_query}")
        
        # Step 2: Execute SPARQL query on Fuseki
        logger.info(f"Executing query on Fuseki endpoint: {fuseki_client.endpoint}")
        results = await fuseki_client.execute_query(sparql_query)
        logger.info(f"Query executed successfully, returned {len(results.get('results', {}).get('bindings', []))} results")
        
        # Step 3: Return results
        return SPARQLQueryResponse(
            sparql_query=sparql_query,
            results=results,
            status="success"
        )
        
    except ValueError as e:
        logger.error(f"Validation error: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error processing query: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    try:
        # Try to connect to Fuseki
        test_query = "ASK { ?s ?p ?o }"
        await fuseki_client.execute_query(test_query)
        return {
            "status": "healthy",
            "fuseki": "connected",
            "gemini": "configured"
        }
    except Exception as e:
        return {
            "status": "degraded",
            "error": str(e)
        }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

