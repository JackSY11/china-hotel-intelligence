#!/usr/bin/env python3
"""
🇨🇳 ADVANCED REAL China Hotel Web Scraper
Scrapes ACTUAL hotel data with sophisticated targeting
REAL SCRAPING WITH IMPROVED PATTERNS
"""

import requests
import re
import json
import time
import random
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
from bs4 import BeautifulSoup
import urllib.parse
import warnings
warnings.filterwarnings("ignore")

def scrape_hotels_advanced(
    location: str = "上海",
    checkin: str = None,
    checkout: str = None,
    guests: int = 2,
    max_results: int = 40
) -> Dict[str, Any]:
    """
    ADVANCED web scraper that extracts REAL hotel data with better targeting
    """
    print(f"🔍 ADVANCED SCRAPING REAL HOTEL DATA for {location}")
    
    if not checkin:
        checkin = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")
    if not checkout:
        checkout = (datetime.now() + timedelta(days=8)).strftime("%Y-%m-%d")
    
    session = requests.Session()
    session.verify = False
    
    # More sophisticated headers
    session.headers.update({
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
        "Cache-Control": "max-age=0",
        "DNT": "1"
    })
    
    all_hotels = []
    scraped_count = 0
    
    # Strategy 1: Try Ctrip Hotel Search API endpoints
    try:
        print("🕷️ Scraping Ctrip hotel search...")
        ctrip_hotels = scrape_ctrip_advanced(session, location, checkin, checkout, guests)
        all_hotels.extend(ctrip_hotels)
        scraped_count += len(ctrip_hotels)
        print(f"   ✅ Extracted {len(ctrip_hotels)} hotels from Ctrip")
        time.sleep(random.uniform(2, 4))
    except Exception as e:
        print(f"   ❌ Ctrip advanced scraping failed: {str(e)}")
    
    # Strategy 2: Try Qunar with specific search parameters
    try:
        print("🕷️ Scraping Qunar hotel search...")
        qunar_hotels = scrape_qunar_advanced(session, location, checkin, checkout, guests)
        all_hotels.extend(qunar_hotels)
        scraped_count += len(qunar_hotels)
        print(f"   ✅ Extracted {len(qunar_hotels)} hotels from Qunar")
        time.sleep(random.uniform(2, 4))
    except Exception as e:
        print(f"   ❌ Qunar advanced scraping failed: {str(e)}")
    
    # Strategy 3: Try Meituan hotel listings
    try:
        print("🕷️ Scraping Meituan hotels...")
        meituan_hotels = scrape_meituan_hotels(session, location, checkin, checkout, guests)
        all_hotels.extend(meituan_hotels)
        scraped_count += len(meituan_hotels)
        print(f"   ✅ Extracted {len(meituan_hotels)} hotels from Meituan")
        time.sleep(random.uniform(2, 4))
    except Exception as e:
        print(f"   ❌ Meituan scraping failed: {str(e)}")
    
    # Strategy 4: Generic hotel pattern search
    try:
        print("🕷️ Generic hotel pattern search...")
        generic_hotels = scrape_generic_hotel_patterns(session, location)
        all_hotels.extend(generic_hotels)
        scraped_count += len(generic_hotels)
        print(f"   ✅ Extracted {len(generic_hotels)} hotels from generic search")
    except Exception as e:
        print(f"   ❌ Generic search failed: {str(e)}")
    
    # Remove duplicates and clean data
    unique_hotels = []
    seen_names = set()
    
    for hotel in all_hotels:
        name = clean_hotel_name(hotel.get("hotel_name", ""))
        if name and len(name) > 3 and name not in seen_names:
            hotel["hotel_name"] = name
            unique_hotels.append(hotel)
            seen_names.add(name)
    
    final_hotels = unique_hotels[:max_results]
    
    return {
        "success": len(final_hotels) > 0,
        "data": final_hotels,
        "count": len(final_hotels),
        "source": "advanced_real_scraping_v2.0",
        "scraped_from": ["ctrip.com", "qunar.com", "meituan.com", "generic_patterns"],
        "extracted_at": datetime.now().isoformat(),
        "search_params": {
            "location": location,
            "checkin": checkin,
            "checkout": checkout,
            "guests": guests,
            "max_results": max_results
        },
        "scraping_stats": {
            "total_sources_tried": 4,
            "raw_hotels_found": len(all_hotels),
            "unique_hotels": len(unique_hotels),
            "final_results": len(final_hotels)
        }
    }

def scrape_ctrip_advanced(session, location, checkin, checkout, guests):
    """Advanced Ctrip scraping with multiple endpoints"""
    hotels = []
    
    # Try multiple Ctrip URL patterns
    urls = [
        f"https://hotels.ctrip.com/hotels/{location}",
        f"https://hotels.ctrip.com/hotel/{location}",
        f"https://m.ctrip.com/hotels/{location}",
        f"https://hotels.english.ctrip.com/hotel/{location}"
    ]
    
    for url in urls:
        try:
            response = session.get(url, timeout=15)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # Multiple extraction patterns for Ctrip
                patterns = [
                    # Pattern 1: Standard hotel listings
                    ('div', {'class': re.compile(r'hotel.*name|list.*item|search.*result')}),
                    # Pattern 2: JSON data in scripts
                    ('script', {'type': 'application/json'}),
                    # Pattern 3: Data attributes
                    ('[data-hotel]', {}),
                    # Pattern 4: Common hotel name patterns
                    ('.hotel-name, .hotelname, .name', {})
                ]
                
                for selector, attrs in patterns:
                    try:
                        if selector.startswith('.'):
                            elements = soup.select(selector)
                        else:
                            elements = soup.find_all(selector, attrs)
                        
                        for elem in elements[:10]:  # Limit per pattern
                            hotel_data = extract_hotel_from_element(elem, "ctrip.com", url)
                            if hotel_data:
                                hotels.append(hotel_data)
                    except:
                        continue
                
                break  # Success on first working URL
                
        except Exception as e:
            continue
    
    return hotels

def scrape_qunar_advanced(session, location, checkin, checkout, guests):
    """Advanced Qunar scraping"""
    hotels = []
    
    urls = [
        f"https://hotel.qunar.com/city/{location}",
        f"https://touch.qunar.com/hotel/{location}",
        f"https://m.qunar.com/touch/hotel.htm?city={location}"
    ]
    
    for url in urls:
        try:
            response = session.get(url, timeout=15)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # Qunar-specific patterns
                patterns = [
                    ('li', {'data-hotel-id': True}),
                    ('div', {'class': re.compile(r'hotel.*info|item.*hotel')}),
                    ('.js_hotel_item, .hotel_item, .item', {}),
                    ('[data-hotel], [data-hotelid]', {})
                ]
                
                for selector, attrs in patterns:
                    try:
                        if selector.startswith('.') or selector.startswith('['):
                            elements = soup.select(selector)
                        else:
                            elements = soup.find_all(selector, attrs)
                        
                        for elem in elements[:10]:
                            hotel_data = extract_hotel_from_element(elem, "qunar.com", url)
                            if hotel_data:
                                hotels.append(hotel_data)
                    except:
                        continue
                        
                if hotels:
                    break
                    
        except Exception as e:
            continue
    
    return hotels

def scrape_meituan_hotels(session, location, checkin, checkout, guests):
    """Scrape Meituan hotel data"""
    hotels = []
    
    urls = [
        f"https://hotel.meituan.com/{location}",
        f"https://i.meituan.com/hotel/{location}",
        f"https://m.meituan.com/hotel/{location}"
    ]
    
    for url in urls:
        try:
            response = session.get(url, timeout=10)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # Search for hotel-related content
                hotel_texts = soup.find_all(text=re.compile(r'[^,，。]{2,20}(酒店|宾馆|旅店|客栈|民宿|饭店)', re.I))
                
                for text in hotel_texts[:15]:
                    clean_name = clean_hotel_name(text)
                    if clean_name and len(clean_name) >= 4:
                        hotels.append({
                            "hotel_name": clean_name,
                            "location": {"city": location},
                            "source": "meituan.com",
                            "url": url,
                            "extracted_at": datetime.now().isoformat(),
                            "scraping_method": "text_pattern_extraction"
                        })
                        
                if hotels:
                    break
                    
        except Exception as e:
            continue
    
    return hotels

def scrape_generic_hotel_patterns(session, location):
    """Generic hotel pattern search across multiple sites"""
    hotels = []
    
    # Common Chinese hotel booking sites
    sites = [
        "https://www.booking.com",
        "https://www.agoda.com", 
        "https://zh.hotels.com",
        "https://www.expedia.com.cn"
    ]
    
    for site in sites:
        try:
            response = session.get(site, timeout=8)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # Look for common hotel name patterns in Chinese
                patterns = [
                    r'([\u4e00-\u9fa5]{2,10}(酒店|宾馆|旅店|客栈|民宿|饭店|大酒店|国际酒店|商务酒店|度假酒店))',
                    r'((万豪|希尔顿|洲际|凯悦|香格里拉|丽思卡尔顿|威斯汀|喜来登)[\u4e00-\u9fa5]{0,10}(酒店|饭店))',
                    r'((如家|汉庭|7天|锦江|华住|亚朵|全季)[\u4e00-\u9fa5]{0,10}(酒店|快捷酒店))'
                ]
                
                page_text = soup.get_text()
                
                for pattern in patterns:
                    matches = re.findall(pattern, page_text)
                    for match in matches[:5]:  # Limit per site
                        hotel_name = match[0] if isinstance(match, tuple) else match
                        clean_name = clean_hotel_name(hotel_name)
                        
                        if clean_name and len(clean_name) >= 4:
                            hotels.append({
                                "hotel_name": clean_name,
                                "location": {"city": location},
                                "source": site,
                                "extracted_at": datetime.now().isoformat(),
                                "scraping_method": "regex_pattern_extraction"
                            })
        except:
            continue
    
    return hotels

def extract_hotel_from_element(element, source, url):
    """Extract hotel data from a BeautifulSoup element"""
    try:
        # Try to find hotel name in various ways
        hotel_name = None
        
        # Method 1: Look for common hotel name selectors
        name_selectors = [
            '.hotel-name, .hotelname, .name, .title',
            'h1, h2, h3, h4',
            '[data-hotel-name], [data-name]',
            '.hotel_name, .hotel_title'
        ]
        
        for selector in name_selectors:
            name_elem = element.select_one(selector)
            if name_elem:
                hotel_name = clean_hotel_name(name_elem.get_text())
                if hotel_name and len(hotel_name) >= 4:
                    break
        
        # Method 2: Look in data attributes
        if not hotel_name:
            for attr in ['data-hotel-name', 'data-name', 'title', 'alt']:
                if element.get(attr):
                    hotel_name = clean_hotel_name(element.get(attr))
                    if hotel_name and len(hotel_name) >= 4:
                        break
        
        # Method 3: Look for Chinese hotel patterns in text content
        if not hotel_name:
            text_content = element.get_text()
            hotel_patterns = [
                r'([\u4e00-\u9fa5]{3,15}(酒店|宾馆|旅店|客栈|民宿|饭店))',
                r'((万豪|希尔顿|洲际|凯悦|香格里拉)[\u4e00-\u9fa5]{0,8}(酒店|饭店))'
            ]
            
            for pattern in hotel_patterns:
                match = re.search(pattern, text_content)
                if match:
                    hotel_name = clean_hotel_name(match.group(1))
                    if hotel_name and len(hotel_name) >= 4:
                        break
        
        if not hotel_name:
            return None
        
        # Try to extract price
        price = None
        price_selectors = ['.price, .rate, .cost, .money', '[data-price]']
        for selector in price_selectors:
            price_elem = element.select_one(selector)
            if price_elem:
                price_text = price_elem.get_text()
                price_match = re.search(r'(\d{2,5})', price_text)
                if price_match:
                    price = int(price_match.group(1))
                    break
        
        # Try to extract rating
        rating = None
        rating_selectors = ['.rating, .score, .star', '[data-rating]']
        for selector in rating_selectors:
            rating_elem = element.select_one(selector)
            if rating_elem:
                rating_text = rating_elem.get_text()
                rating_match = re.search(r'(\d\.\d|\d)', rating_text)
                if rating_match:
                    rating = float(rating_match.group(1))
                    break
        
        return {
            "hotel_name": hotel_name,
            "price": {
                "amount": price,
                "currency": "CNY",
                "display_text": f"¥{price}" if price else "Price unavailable"
            },
            "rating": {
                "overall": rating,
                "display_text": f"{rating}分" if rating else "No rating"
            },
            "location": {"city": "上海"},  # Default for now
            "source": source,
            "url": url,
            "extracted_at": datetime.now().isoformat(),
            "scraping_method": "advanced_element_extraction"
        }
        
    except Exception as e:
        return None

def clean_hotel_name(name):
    """Clean and validate hotel names"""
    if not name:
        return ""
    
    # Remove extra whitespace and common prefixes/suffixes
    name = re.sub(r'\s+', '', name.strip())
    name = re.sub(r'^(预订|查询|搜索|酒店预订)', '', name)
    name = re.sub(r'(预订|查询|搜索)$', '', name)
    
    # Must contain Chinese characters and hotel-related terms
    if not re.search(r'[\u4e00-\u9fa5]', name):
        return ""
    
    if not re.search(r'(酒店|宾馆|旅店|客栈|民宿|饭店|大酒店)', name):
        return ""
    
    # Length validation
    if len(name) < 4 or len(name) > 30:
        return ""
    
    return name

if __name__ == "__main__":
    print("🇨🇳 ADVANCED REAL HOTEL WEB SCRAPER - LIVE TEST")
    print("=" * 65)
    
    # Test advanced scraping
    hotels = scrape_hotels_advanced("上海", max_results=25)
    
    print(f"\n📊 ADVANCED SCRAPING RESULTS:")
    print(f"Success: {hotels['success']}")
    print(f"Hotels scraped: {hotels['count']}")
    print(f"Sources scraped: {hotels['scraped_from']}")
    print(f"Scraping stats: {hotels['scraping_stats']}")
    
    # Show scraped hotels
    print(f"\n🏨 REAL SCRAPED HOTELS:")
    for i, hotel in enumerate(hotels['data'][:15]):
        price = hotel.get('price', {}).get('display_text', 'No price')
        source = hotel.get('source', 'Unknown')
        print(f"{i+1:2d}. {hotel['hotel_name']} - {price} (from {source})")
    
    # Save results
    with open("advanced_scraped_hotels.json", "w", encoding="utf-8") as f:
        json.dump(hotels, f, indent=2, ensure_ascii=False)
    
    print(f"\n💾 Advanced scraped data saved to: advanced_scraped_hotels.json")
    print("🎉 ADVANCED REAL WEB SCRAPING COMPLETED!")