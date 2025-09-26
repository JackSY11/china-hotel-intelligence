#!/usr/bin/env python3
"""
Test script for the real Playwright hotel scraper
Tests multiple cities and validates results
"""

import asyncio
import json
from datetime import datetime
from real_playwright_scraper import scrape_hotels_real

async def test_multiple_cities():
    """Test scraping multiple Chinese cities"""
    test_cities = [
        {"city": "Shanghai", "chinese": "上海", "max_results": 25},
        {"city": "Beijing", "chinese": "北京", "max_results": 20},
        {"city": "Shenzhen", "chinese": "深圳", "max_results": 15},
        {"city": "Guangzhou", "chinese": "广州", "max_results": 10}
    ]
    
    print("🇨🇳 PLAYWRIGHT HOTEL SCRAPER - COMPREHENSIVE TEST")
    print("=" * 65)
    
    all_results = {}
    
    for city_info in test_cities:
        city = city_info["city"]
        chinese = city_info["chinese"]
        max_results = city_info["max_results"]
        
        print(f"\n🌆 Testing {city} ({chinese})...")
        print(f"   Target: {max_results} hotels")
        
        try:
            # Test with Chinese name first
            results = await scrape_hotels_real(
                location=chinese,
                max_results=max_results
            )
            
            print(f"   ✅ Success: {results['success']}")
            print(f"   🏨 Hotels found: {results['count']}")
            print(f"   🌐 Sources used: {', '.join(results['scraped_from'])}")
            
            # Show sample hotels
            if results['data']:
                print(f"   📋 Sample hotels:")
                for i, hotel in enumerate(results['data'][:5]):
                    name = hotel['hotel_name'][:40] + "..." if len(hotel['hotel_name']) > 40 else hotel['hotel_name']
                    price = hotel.get('price', {}).get('display_text', 'No price')
                    source = hotel.get('source', 'Unknown')
                    print(f"      {i+1}. {name} - {price} ({source})")
            
            all_results[city] = results
            
            # Small delay between cities
            await asyncio.sleep(2)
            
        except Exception as e:
            print(f"   ❌ Failed to scrape {city}: {e}")
            all_results[city] = {"success": False, "error": str(e)}
    
    # Save comprehensive results
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"playwright_test_results_{timestamp}.json"
    
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(all_results, f, indent=2, ensure_ascii=False)
    
    print(f"\n💾 Comprehensive test results saved to: {filename}")
    
    # Summary statistics
    print(f"\n📊 TEST SUMMARY:")
    print("=" * 30)
    
    total_hotels = 0
    successful_cities = 0
    
    for city, result in all_results.items():
        if result.get('success', False):
            successful_cities += 1
            total_hotels += result.get('count', 0)
            print(f"✅ {city}: {result.get('count', 0)} hotels")
        else:
            print(f"❌ {city}: Failed")
    
    print(f"\nOverall Success Rate: {successful_cities}/{len(test_cities)} cities")
    print(f"Total Hotels Scraped: {total_hotels}")
    
    if total_hotels > 0:
        print("🎉 REAL PLAYWRIGHT SCRAPING SUCCESS!")
    else:
        print("⚠️  No hotels scraped - check setup and internet connection")

async def test_single_city_detailed():
    """Detailed test of a single city"""
    print("\n🔍 DETAILED SINGLE CITY TEST")
    print("=" * 40)
    
    city = "Shanghai"
    print(f"Testing {city} with detailed analysis...")
    
    results = await scrape_hotels_real(city, max_results=30)
    
    if results['success']:
        print(f"✅ Successfully scraped {results['count']} hotels")
        
        # Analyze sources
        source_counts = {}
        for hotel in results['data']:
            source = hotel.get('source', 'unknown')
            source_counts[source] = source_counts.get(source, 0) + 1
        
        print("\n📊 Source Distribution:")
        for source, count in source_counts.items():
            print(f"   {source}: {count} hotels")
        
        # Analyze prices
        prices = [h.get('price', {}).get('amount') for h in results['data'] if h.get('price', {}).get('amount')]
        if prices:
            avg_price = sum(prices) / len(prices)
            print(f"\n💰 Price Analysis:")
            print(f"   Hotels with prices: {len(prices)}/{results['count']}")
            print(f"   Average price: ${avg_price:.2f}")
            print(f"   Price range: ${min(prices)} - ${max(prices)}")
        
        # Show all hotels
        print(f"\n🏨 ALL HOTELS FOUND:")
        for i, hotel in enumerate(results['data']):
            name = hotel['hotel_name']
            price = hotel.get('price', {}).get('display_text', 'No price')
            rating = hotel.get('rating', {}).get('display_text', 'No rating')
            source = hotel.get('source', 'Unknown')
            print(f"{i+1:2d}. {name}")
            print(f"     Price: {price} | Rating: {rating} | Source: {source}")
    else:
        print("❌ Failed to scrape hotels")

async def main():
    """Main test function"""
    print("🚀 STARTING PLAYWRIGHT SCRAPER TESTS")
    print("=" * 50)
    
    # Test 1: Multiple cities
    await test_multiple_cities()
    
    # Small break
    await asyncio.sleep(3)
    
    # Test 2: Detailed single city
    await test_single_city_detailed()
    
    print("\n🏁 ALL TESTS COMPLETED!")
    print("Check the generated JSON files for detailed results")

if __name__ == "__main__":
    asyncio.run(main())