#!/usr/bin/env python3
"""
Quick test of the Playwright scraper
"""

import asyncio
import json
from datetime import datetime
from real_playwright_scraper import scrape_hotels_real

async def quick_test():
    """Quick test with limited scope"""
    print("🇨🇳 QUICK PLAYWRIGHT SCRAPER TEST")
    print("=" * 40)
    
    try:
        # Test with just 10 hotels to be fast
        print("🌆 Testing Shanghai...")
        results = await scrape_hotels_real("Shanghai", max_results=10)
        
        print(f"✅ Success: {results['success']}")
        print(f"🏨 Hotels found: {results['count']}")
        print(f"🌐 Sources: {', '.join(results['scraped_from'])}")
        
        if results['data']:
            print("\n📋 Sample hotels found:")
            for i, hotel in enumerate(results['data'][:5]):
                name = hotel['hotel_name'][:30] + "..." if len(hotel['hotel_name']) > 30 else hotel['hotel_name']
                price = hotel.get('price', {}).get('display_text', 'No price')
                source = hotel.get('source', 'Unknown')
                print(f"  {i+1}. {name} - {price} ({source})")
        
        print("\n🎉 QUICK TEST COMPLETED!")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")

if __name__ == "__main__":
    asyncio.run(quick_test())