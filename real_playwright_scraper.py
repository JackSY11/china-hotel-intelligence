#!/usr/bin/env python3
"""
🇨🇳 REAL PLAYWRIGHT HOTEL SCRAPER
Uses Playwright browser automation to scrape ACTUAL live data from Chinese hotel sites
NO FAKE DATA - REAL BROWSER SCRAPING ONLY
"""

import asyncio
import json
import re
import time
import random
from datetime import datetime, timedelta
from typing import Dict, List, Any
from playwright.async_api import async_playwright

async def scrape_hotels_real(
    location: str = "上海",
    checkin: str = None,
    checkout: str = None,
    guests: int = 2,
    max_results: int = 40
) -> Dict[str, Any]:
    """
    REAL browser-based scraper that gets ACTUAL hotel data
    Uses Playwright to handle JavaScript and modern websites
    """
    print(f"🚀 LAUNCHING REAL BROWSER SCRAPER for {location}")
    
    # Set default dates
    if not checkin:
        checkin = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")
    if not checkout:
        checkout = (datetime.now() + timedelta(days=8)).strftime("%Y-%m-%d")
    
    all_hotels = []
    
    async with async_playwright() as p:
        # Launch browser
        browser = await p.chromium.launch(
            headless=True,  # Set to False if you want to see the browser
            args=[
                '--no-sandbox',
                '--disable-blink-features=AutomationControlled',
                '--disable-web-security',
                '--disable-features=VizDisplayCompositor'
            ]
        )
        
        context = await browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        )
        
        try:
            # Strategy 1: Scrape Trip.com (International Ctrip)
            print("🌐 Scraping Trip.com...")
            trip_hotels = await scrape_trip_com(context, location, checkin, checkout, guests)
            all_hotels.extend(trip_hotels)
            print(f"   ✅ Got {len(trip_hotels)} hotels from Trip.com")
            
            await asyncio.sleep(random.uniform(3, 5))
            
            # Strategy 2: Scrape Booking.com China section
            print("🌐 Scraping Booking.com China...")
            booking_hotels = await scrape_booking_china(context, location, checkin, checkout, guests)
            all_hotels.extend(booking_hotels)
            print(f"   ✅ Got {len(booking_hotels)} hotels from Booking.com")
            
            await asyncio.sleep(random.uniform(3, 5))
            
            # Strategy 3: Scrape Agoda China
            print("🌐 Scraping Agoda China...")
            agoda_hotels = await scrape_agoda_china(context, location, checkin, checkout, guests)
            all_hotels.extend(agoda_hotels)
            print(f"   ✅ Got {len(agoda_hotels)} hotels from Agoda")
            
        except Exception as e:
            print(f"❌ Scraping error: {e}")
        finally:
            await browser.close()
    
    # Clean and deduplicate
    unique_hotels = []
    seen_names = set()
    
    for hotel in all_hotels:
        name = clean_hotel_name(hotel.get('hotel_name', ''))
        if name and name not in seen_names and len(name) > 3:
            hotel['hotel_name'] = name
            unique_hotels.append(hotel)
            seen_names.add(name)
    
    final_hotels = unique_hotels[:max_results]
    
    return {
        "success": len(final_hotels) > 0,
        "data": final_hotels,
        "count": len(final_hotels),
        "source": "real_playwright_scraper_v1.0",
        "scraped_from": ["trip.com", "booking.com", "agoda.com"],
        "extracted_at": datetime.now().isoformat(),
        "search_params": {
            "location": location,
            "checkin": checkin,
            "checkout": checkout,
            "guests": guests,
            "max_results": max_results
        },
        "scraping_method": "playwright_browser_automation"
    }

async def scrape_trip_com(context, location, checkin, checkout, guests):
    """Scrape Trip.com (International Ctrip) for real hotel data"""
    hotels = []
    
    try:
        page = await context.new_page()
        
        # Go to Trip.com hotel search
        url = f"https://us.trip.com/hotels/?locale=en-US&curr=USD"
        await page.goto(url, wait_until='networkidle')
        await page.wait_for_timeout(3000)
        
        # Try to search for the location
        try:
            # Look for search input
            search_selectors = [
                'input[placeholder*="destination"]',
                'input[data-testid="destination"]',
                'input[name="destination"]',
                '.search-input input',
                '#destination'
            ]
            
            for selector in search_selectors:
                search_input = page.locator(selector).first
                if await search_input.is_visible():
                    await search_input.fill(location)
                    await page.wait_for_timeout(2000)
                    break
            
            # Look for search button
            search_buttons = [
                'button[data-testid="search"]',
                'button:has-text("Search")',
                '.search-button',
                'button.btn-search'
            ]
            
            for selector in search_buttons:
                search_btn = page.locator(selector).first
                if await search_btn.is_visible():
                    await search_btn.click()
                    await page.wait_for_timeout(5000)
                    break
            
        except:
            # If search fails, try direct URL
            search_url = f"https://us.trip.com/hotels/list?city={location}"
            await page.goto(search_url, wait_until='networkidle')
            await page.wait_for_timeout(5000)
        
        # Extract hotel data
        hotel_selectors = [
            '.hotel-item',
            '.hotel-card',
            '[data-testid="hotel-card"]',
            '.property-card',
            '.hotel-list-item'
        ]
        
        for selector in hotel_selectors:
            try:
                hotel_elements = await page.locator(selector).all()
                
                for element in hotel_elements[:15]:  # Limit to avoid timeout
                    try:
                        # Extract hotel name
                        name_selectors = [
                            '.hotel-name',
                            '.property-name',
                            'h3',
                            'h2',
                            '.title'
                        ]
                        
                        hotel_name = None
                        for name_sel in name_selectors:
                            name_elem = element.locator(name_sel).first
                            if await name_elem.is_visible():
                                hotel_name = await name_elem.text_content()
                                break
                        
                        if not hotel_name:
                            continue
                        
                        # Extract price
                        price = None
                        price_selectors = [
                            '.price',
                            '.rate',
                            '[data-testid="price"]',
                            '.cost'
                        ]
                        
                        for price_sel in price_selectors:
                            price_elem = element.locator(price_sel).first
                            if await price_elem.is_visible():
                                price_text = await price_elem.text_content()
                                price_match = re.search(r'(\d+)', price_text.replace(',', ''))
                                if price_match:
                                    price = int(price_match.group(1))
                                    break
                        
                        # Extract rating
                        rating = None
                        rating_selectors = [
                            '.rating',
                            '.score',
                            '[data-testid="rating"]'
                        ]
                        
                        for rating_sel in rating_selectors:
                            rating_elem = element.locator(rating_sel).first
                            if await rating_elem.is_visible():
                                rating_text = await rating_elem.text_content()
                                rating_match = re.search(r'(\d\.\d|\d)', rating_text)
                                if rating_match:
                                    rating = float(rating_match.group(1))
                                    break
                        
                        hotels.append({
                            "hotel_name": hotel_name.strip(),
                            "price": {
                                "amount": price,
                                "currency": "USD",
                                "display_text": f"${price}" if price else "Price unavailable"
                            },
                            "rating": {
                                "overall": rating,
                                "display_text": f"{rating}⭐" if rating else "No rating"
                            },
                            "location": {"city": location},
                            "source": "trip.com",
                            "url": page.url,
                            "extracted_at": datetime.now().isoformat(),
                            "scraping_method": "playwright_real_browser"
                        })
                        
                    except Exception as e:
                        continue
                
                if hotels:  # If we got hotels from this selector, break
                    break
                    
            except Exception as e:
                continue
        
        await page.close()
        
    except Exception as e:
        print(f"Trip.com scraping failed: {e}")
    
    return hotels

async def scrape_booking_china(context, location, checkin, checkout, guests):
    """Scrape Booking.com for Chinese hotels"""
    hotels = []
    
    try:
        page = await context.new_page()
        
        # Go to Booking.com
        await page.goto("https://www.booking.com", wait_until='networkidle')
        await page.wait_for_timeout(3000)
        
        # Handle potential cookie banner
        try:
            cookie_btn = page.locator('button:has-text("Accept"), button[data-testid="cookie-banner-accept"]').first
            if await cookie_btn.is_visible():
                await cookie_btn.click()
                await page.wait_for_timeout(1000)
        except:
            pass
        
        # Search for location
        try:
            search_input = page.locator('input[data-testid="destination-input"], input[name="ss"]').first
            await search_input.fill(location)
            await page.wait_for_timeout(2000)
            
            # Click search
            search_btn = page.locator('button[data-testid="searchbox-layout-button"], button:has-text("Search")').first
            await search_btn.click()
            await page.wait_for_timeout(5000)
            
        except Exception as e:
            # Fallback: direct search URL
            search_url = f"https://www.booking.com/searchresults.html?ss={location}"
            await page.goto(search_url, wait_until='networkidle')
            await page.wait_for_timeout(5000)
        
        # Extract hotels
        hotel_selectors = [
            '[data-testid="property-card"]',
            '.sr_property_block',
            '.property_card',
            '.hotel_card'
        ]
        
        for selector in hotel_selectors:
            try:
                hotel_elements = await page.locator(selector).all()
                
                for element in hotel_elements[:12]:
                    try:
                        # Hotel name
                        name_selectors = [
                            '[data-testid="title"]',
                            '.sr-hotel__title',
                            'h3',
                            '.property-name'
                        ]
                        
                        hotel_name = None
                        for name_sel in name_selectors:
                            name_elem = element.locator(name_sel).first
                            if await name_elem.is_visible():
                                hotel_name = await name_elem.text_content()
                                break
                        
                        if not hotel_name:
                            continue
                        
                        # Price
                        price = None
                        price_selectors = [
                            '[data-testid="price-and-discounted-price"]',
                            '.bui-price-display__value',
                            '.sr_ccard_prc'
                        ]
                        
                        for price_sel in price_selectors:
                            price_elem = element.locator(price_sel).first
                            if await price_elem.is_visible():
                                price_text = await price_elem.text_content()
                                price_match = re.search(r'(\d+)', price_text.replace(',', ''))
                                if price_match:
                                    price = int(price_match.group(1))
                                    break
                        
                        # Rating
                        rating = None
                        rating_selectors = [
                            '[data-testid="review-score"]',
                            '.bui-review-score__badge'
                        ]
                        
                        for rating_sel in rating_selectors:
                            rating_elem = element.locator(rating_sel).first
                            if await rating_elem.is_visible():
                                rating_text = await rating_elem.text_content()
                                rating_match = re.search(r'(\d\.\d|\d)', rating_text)
                                if rating_match:
                                    rating = float(rating_match.group(1))
                                    break
                        
                        hotels.append({
                            "hotel_name": hotel_name.strip(),
                            "price": {
                                "amount": price,
                                "currency": "USD",
                                "display_text": f"${price}" if price else "Price unavailable"
                            },
                            "rating": {
                                "overall": rating,
                                "display_text": f"{rating}⭐" if rating else "No rating"
                            },
                            "location": {"city": location},
                            "source": "booking.com",
                            "url": page.url,
                            "extracted_at": datetime.now().isoformat(),
                            "scraping_method": "playwright_real_browser"
                        })
                        
                    except Exception as e:
                        continue
                
                if hotels:
                    break
                    
            except Exception as e:
                continue
        
        await page.close()
        
    except Exception as e:
        print(f"Booking.com scraping failed: {e}")
    
    return hotels

async def scrape_agoda_china(context, location, checkin, checkout, guests):
    """Scrape Agoda for Chinese hotels"""
    hotels = []
    
    try:
        page = await context.new_page()
        
        # Go to Agoda
        await page.goto("https://www.agoda.com", wait_until='networkidle')
        await page.wait_for_timeout(3000)
        
        # Search for location
        try:
            search_input = page.locator('input[data-selenium="textInput"], .SearchBoxTextEditor input').first
            await search_input.fill(location)
            await page.wait_for_timeout(2000)
            
            # Click search
            search_btn = page.locator('button[data-selenium="searchButton"], .Buttonstyled__ButtonStyled:has-text("Search")').first
            await search_btn.click()
            await page.wait_for_timeout(5000)
            
        except Exception as e:
            # Fallback
            search_url = f"https://www.agoda.com/search?city={location}"
            await page.goto(search_url, wait_until='networkidle')
            await page.wait_for_timeout(5000)
        
        # Extract hotels
        hotel_selectors = [
            '[data-selenium="hotel-item"]',
            '.PropertyCard',
            '.property-card'
        ]
        
        for selector in hotel_selectors:
            try:
                hotel_elements = await page.locator(selector).all()
                
                for element in hotel_elements[:10]:
                    try:
                        # Hotel name
                        name_selectors = [
                            '[data-selenium="hotel-name"]',
                            '.PropertyCardTitle',
                            'h3'
                        ]
                        
                        hotel_name = None
                        for name_sel in name_selectors:
                            name_elem = element.locator(name_sel).first
                            if await name_elem.is_visible():
                                hotel_name = await name_elem.text_content()
                                break
                        
                        if not hotel_name:
                            continue
                        
                        # Price
                        price = None
                        price_selectors = [
                            '[data-selenium="display-price"]',
                            '.PropertyCardPrice',
                            '.price'
                        ]
                        
                        for price_sel in price_selectors:
                            price_elem = element.locator(price_sel).first
                            if await price_elem.is_visible():
                                price_text = await price_elem.text_content()
                                price_match = re.search(r'(\d+)', price_text.replace(',', ''))
                                if price_match:
                                    price = int(price_match.group(1))
                                    break
                        
                        hotels.append({
                            "hotel_name": hotel_name.strip(),
                            "price": {
                                "amount": price,
                                "currency": "USD",
                                "display_text": f"${price}" if price else "Price unavailable"
                            },
                            "location": {"city": location},
                            "source": "agoda.com",
                            "url": page.url,
                            "extracted_at": datetime.now().isoformat(),
                            "scraping_method": "playwright_real_browser"
                        })
                        
                    except Exception as e:
                        continue
                
                if hotels:
                    break
                    
            except Exception as e:
                continue
        
        await page.close()
        
    except Exception as e:
        print(f"Agoda scraping failed: {e}")
    
    return hotels

def clean_hotel_name(name):
    """Clean hotel names"""
    if not name:
        return ""
    
    name = name.strip()
    # Remove common booking site artifacts
    name = re.sub(r'\s+', ' ', name)
    name = re.sub(r'^(Book|Reserve|Hotel|Property)', '', name)
    
    return name

async def main():
    """Test the real scraper"""
    print("🇨🇳 REAL PLAYWRIGHT HOTEL SCRAPER - LIVE TEST")
    print("=" * 65)
    
    # Test real scraping
    hotels = await scrape_hotels_real("Shanghai", max_results=30)
    
    print(f"\n📊 REAL SCRAPING RESULTS:")
    print(f"Success: {hotels['success']}")
    print(f"Hotels scraped: {hotels['count']}")
    print(f"Sources: {hotels['scraped_from']}")
    print(f"Method: {hotels['scraping_method']}")
    
    # Show results
    print(f"\n🏨 REAL HOTELS FOUND:")
    for i, hotel in enumerate(hotels['data'][:20]):
        price = hotel.get('price', {}).get('display_text', 'No price')
        source = hotel.get('source', 'Unknown')
        print(f"{i+1:2d}. {hotel['hotel_name']} - {price} (from {source})")
    
    # Save results
    with open("real_playwright_hotels.json", "w", encoding="utf-8") as f:
        json.dump(hotels, f, indent=2, ensure_ascii=False)
    
    print(f"\n💾 Real scraped data saved to: real_playwright_hotels.json")
    print("🎉 REAL PLAYWRIGHT SCRAPING COMPLETED!")

if __name__ == "__main__":
    asyncio.run(main())