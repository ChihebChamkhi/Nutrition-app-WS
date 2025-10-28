"""
Quick test to verify Gemini API is working.
"""

import asyncio
from services.sparql_converter import SPARQLConverter
from config import settings

async def test_gemini():
    """Test if Gemini API can convert a question to SPARQL."""
    
    print("Testing Gemini API...")
    print(f"Using API Key: {settings.GEMINI_API_KEY[:10]}...")
    
    try:
        converter = SPARQLConverter(api_key=settings.GEMINI_API_KEY)
        
        # Test question
        test_question = "Quels aliments sont adaptés pour une allergie aux noix ?"
        print(f"\nTest Question: {test_question}")
        print("\nConverting to SPARQL...")
        
        sparql = await converter.convert_to_sparql(test_question)
        
        print("\nSUCCESS! Generated SPARQL Query:")
        print("-" * 80)
        print(sparql)
        print("-" * 80)
        
        return True
        
    except Exception as e:
        print(f"\nERROR: {str(e)}")
        return False


if __name__ == "__main__":
    result = asyncio.run(test_gemini())
    if result:
        print("\nGemini API is working correctly!")
    else:
        print("\nGemini API test failed. Check your configuration.")
