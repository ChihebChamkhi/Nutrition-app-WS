"""
Test script to verify all components of the Nutrition and Well-being system.
"""

import asyncio
import sys
from config import settings


async def test_fuseki():
    """Test connection to Fuseki server."""
    try:
        from services.fuseki_client import FusekiClient
        
        print("🔍 Testing Fuseki connection...")
        client = FusekiClient(endpoint=settings.FUSEKI_ENDPOINT)
        
        test_query = "ASK { ?s ?p ?o }"
        result = await client.execute_query(test_query)
        
        print("✅ Fuseki connection successful!")
        return True
    except Exception as e:
        print(f"❌ Fuseki connection failed: {str(e)}")
        return False


async def test_gemini():
    """Test Gemini API connection."""
    try:
        from services.sparql_converter import SPARQLConverter
        
        print("🔍 Testing Gemini API...")
        converter = SPARQLConverter(api_key=settings.GEMINI_API_KEY)
        
        test_question = "Quels sont les aliments ?"
        sparql = await converter.convert_to_sparql(test_question)
        
        print(f"✅ Gemini API working! Generated query:")
        print(sparql[:200] + "..." if len(sparql) > 200 else sparql)
        return True
    except Exception as e:
        print(f"❌ Gemini API failed: {str(e)}")
        return False


async def test_full_pipeline():
    """Test the complete pipeline."""
    try:
        from services.sparql_converter import SPARQLConverter
        from services.fuseki_client import FusekiClient
        
        print("\n🔍 Testing complete pipeline...")
        
        # Step 1: Convert question to SPARQL
        converter = SPARQLConverter(api_key=settings.GEMINI_API_KEY)
        question = "Quels sont les aliments ?"
        sparql = await converter.convert_to_sparql(question)
        
        print(f"Generated SPARQL: {sparql[:150]}...")
        
        # Step 2: Execute on Fuseki
        client = FusekiClient(endpoint=settings.FUSEKI_ENDPOINT)
        results = await client.execute_query(sparql)
        
        print("✅ Complete pipeline working!")
        print(f"Results: {len(results.get('results', {}).get('bindings', []))} results")
        return True
        
    except Exception as e:
        print(f"❌ Pipeline failed: {str(e)}")
        return False


async def main():
    """Run all tests."""
    print("=" * 60)
    print("🧪 Testing Nutrition & Well-being System Components")
    print("=" * 60)
    print()
    
    # Test 1: Fuseki
    fuseki_ok = await test_fuseki()
    print()
    
    # Test 2: Gemini
    gemini_ok = await test_gemini()
    print()
    
    # Test 3: Full pipeline (only if both above succeeded)
    if fuseki_ok and gemini_ok:
        pipeline_ok = await test_full_pipeline()
    else:
        print("⚠️  Skipping full pipeline test due to previous failures")
        pipeline_ok = False
    
    print()
    print("=" * 60)
    print("📊 Test Results Summary")
    print("=" * 60)
    print(f"Fuseki: {'✅ PASS' if fuseki_ok else '❌ FAIL'}")
    print(f"Gemini: {'✅ PASS' if gemini_ok else '❌ FAIL'}")
    print(f"Pipeline: {'✅ PASS' if pipeline_ok else '❌ FAIL'}")
    print("=" * 60)
    
    if fuseki_ok and gemini_ok and pipeline_ok:
        print("\n🎉 All systems operational!")
        return 0
    else:
        print("\n⚠️  Some components need attention")
        return 1


if __name__ == "__main__":
    try:
        exit_code = asyncio.run(main())
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n⚠️  Tests interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")
        sys.exit(1)

