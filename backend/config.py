"""
Configuration settings for the application.
"""

import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Gemini API configuration
    # Obtenez votre clé sur : https://makersuite.google.com/app/apikey
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "AIzaSyAWidw1-ZEZuxCbwRtjAQB03UaijmHbWZE")
    
    # Fuseki endpoint configuration
    FUSEKI_ENDPOINT: str = "http://localhost:3030/nutrition_ontology/sparql"
    
    # Default Fuseki service (can be overridden)
    FUSEKI_SERVICE: str = "nutrition_ontology"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# Create global settings instance
settings = Settings()

