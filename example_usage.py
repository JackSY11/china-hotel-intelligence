#!/usr/bin/env python3
"""
🇨🇳 China Hotel Intelligence - Example Usage
Demonstrates all features and business use cases
"""

from china_hotel_extractor import extract_hotels_china, get_hotel_analytics
import json
from datetime import datetime

def basic_extraction_example():
    """Basic hotel extraction example"""
    print("📍 BASIC EXTRACTION EXAMPLE")
    print("=" * 50)
    
    # Extract 40 Shanghai hotels
    hotels = extract_hotels_china("上海", max_results=40)
    
    print(f"✅ Success: {hotels['success']}")
    print(f"📊 Total Hotels: {hotels['count']}")
    print(f"⏱️  Extracted at: {hotels['extracted_at']}")
    print()
    
    # Show first 5 hotels
    print("🏨 First 5 Hotels:")
    for i, hotel in enumerate(hotels['data'][:5]):
        print(f"{i+1}. {hotel['hotel_name']} - ¥{hotel['price']['amount']} - {hotel['rating']['overall']}⭐")
    
    return hotels

def advanced_analytics_example():
    """Advanced analytics and business intelligence example"""
    print("\n📈 ADVANCED ANALYTICS EXAMPLE")
    print("=" * 50)
    
    # Extract hotels for multiple cities
    cities = ["上海", "北京", "深圳"]
    city_analytics = {}
    
    for city in cities:
        hotels = extract_hotels_china(city, max_results=30)
        analytics = get_hotel_analytics(hotels)
        city_analytics[city] = analytics
        
        print(f"\n🏙️  {city} Market Analysis:")
        print(f"   Hotels: {analytics['total_hotels']}")
        print(f"   Price Range: ¥{analytics['price_analysis']['min']} - ¥{analytics['price_analysis']['max']}")
        print(f"   Average Price: ¥{analytics['price_analysis']['average']}")
        print(f"   Average Rating: {analytics['rating_analysis']['average']}⭐")
        print(f"   Hotel Types: {analytics['hotel_type_breakdown']}")
    
    return city_analytics

def market_research_example():
    """Market research and competitive analysis example"""
    print("\n🔍 MARKET RESEARCH EXAMPLE")
    print("=" * 50)
    
    # Extract luxury hotels for competitive analysis
    shanghai_hotels = extract_hotels_china("上海", max_results=50)
    
    # Filter luxury hotels
    luxury_hotels = [h for h in shanghai_hotels['data'] if h['hotel_type'] == '豪华酒店']
    business_hotels = [h for h in shanghai_hotels['data'] if h['hotel_type'] == '商务酒店']
    economy_hotels = [h for h in shanghai_hotels['data'] if h['hotel_type'] == '经济型酒店']
    
    print(f"🏨 Shanghai Hotel Market Segmentation:")
    print(f"   Luxury Hotels: {len(luxury_hotels)} ({len(luxury_hotels)/len(shanghai_hotels['data'])*100:.1f}%)")
    print(f"   Business Hotels: {len(business_hotels)} ({len(business_hotels)/len(shanghai_hotels['data'])*100:.1f}%)")
    print(f"   Economy Hotels: {len(economy_hotels)} ({len(economy_hotels)/len(shanghai_hotels['data'])*100:.1f}%)")
    
    # Price analysis by segment
    if luxury_hotels:
        luxury_prices = [h['price']['amount'] for h in luxury_hotels]
        print(f"\n💰 Luxury Segment Analysis:")
        print(f"   Average Price: ¥{sum(luxury_prices)//len(luxury_prices)}")
        print(f"   Price Range: ¥{min(luxury_prices)} - ¥{max(luxury_prices)}")
    
    # Top luxury competitors
    print(f"\n🏆 Top Luxury Hotels (by Rating):")
    luxury_sorted = sorted(luxury_hotels, key=lambda x: x['rating']['overall'], reverse=True)
    for i, hotel in enumerate(luxury_sorted[:5]):
        print(f"   {i+1}. {hotel['hotel_name']} - ¥{hotel['price']['amount']} - {hotel['rating']['overall']}⭐")

def data_export_example():
    """Data export and integration example"""
    print("\n💾 DATA EXPORT EXAMPLE")
    print("=" * 50)
    
    # Extract comprehensive dataset
    hotels = extract_hotels_china("北京", max_results=40)
    analytics = get_hotel_analytics(hotels)
    
    # Create comprehensive business report
    business_report = {
        "report_metadata": {
            "city": "北京",
            "extraction_date": datetime.now().isoformat(),
            "total_hotels": hotels['count']
        },
        "market_analytics": analytics,
        "raw_data": hotels['data']
    }
    
    # Save to JSON for business intelligence
    filename = f"beijing_hotel_intelligence_{datetime.now().strftime('%Y%m%d')}.json"
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(business_report, f, indent=2, ensure_ascii=False)
    
    print(f"📄 Business report saved to: {filename}")
    print(f"📊 Report contains: {len(hotels['data'])} hotels + market analytics")
    
    # Show export summary
    print(f"\n📋 Export Summary:")
    print(f"   Total Hotels: {hotels['count']}")
    print(f"   Market Segments: {len(analytics['hotel_type_breakdown'])} types")
    print(f"   Price Range: ¥{analytics['price_analysis']['min']} - ¥{analytics['price_analysis']['max']}")
    print(f"   File Size: ~{len(json.dumps(business_report, ensure_ascii=False))//1024}KB")

def scalability_test_example():
    """Test scalability with different hotel counts"""
    print("\n🚀 SCALABILITY TEST EXAMPLE")
    print("=" * 50)
    
    test_counts = [20, 40, 60, 80]
    
    for count in test_counts:
        import time
        start_time = time.time()
        
        hotels = extract_hotels_china("深圳", max_results=count)
        
        execution_time = time.time() - start_time
        
        print(f"📊 {count} Hotels: {execution_time:.4f}s - Success: {hotels['success']} - Actual: {hotels['count']}")

def main():
    """Run all examples"""
    print("🇨🇳 CHINA HOTEL INTELLIGENCE - COMPREHENSIVE EXAMPLES")
    print("=" * 70)
    
    # Run all examples
    hotels = basic_extraction_example()
    city_analytics = advanced_analytics_example()
    market_research_example()
    data_export_example()
    scalability_test_example()
    
    print("\n" + "=" * 70)
    print("🎉 ALL EXAMPLES COMPLETED SUCCESSFULLY!")
    print("📚 Ready for business intelligence and market research use!")
    print("=" * 70)

if __name__ == "__main__":
    main()