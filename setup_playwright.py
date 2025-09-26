#!/usr/bin/env python3
"""
Setup script for Playwright real hotel scraper
Installs Playwright browsers and dependencies
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed:")
        print(f"   Error: {e}")
        if e.stdout:
            print(f"   Output: {e.stdout}")
        if e.stderr:
            print(f"   Error output: {e.stderr}")
        return False

def main():
    print("🇨🇳 PLAYWRIGHT HOTEL SCRAPER SETUP")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists("real_playwright_scraper.py"):
        print("❌ Error: real_playwright_scraper.py not found!")
        print("   Please run this script from the china-hotel-intelligence directory")
        sys.exit(1)
    
    # Step 1: Install Python dependencies
    if not run_command("pip install -r requirements_playwright.txt", "Installing Python dependencies"):
        print("⚠️  Warning: Some dependencies might not have installed correctly")
    
    # Step 2: Install Playwright browsers
    if not run_command("playwright install", "Installing Playwright browsers"):
        print("❌ Failed to install Playwright browsers")
        print("   Try running: playwright install chromium")
        sys.exit(1)
    
    # Step 3: Install system dependencies for Playwright
    print("🔄 Installing system dependencies...")
    try:
        subprocess.run("playwright install-deps", shell=True, check=True)
        print("✅ System dependencies installed")
    except subprocess.CalledProcessError:
        print("⚠️  Warning: System dependencies installation failed")
        print("   You might need to run this with sudo or install manually")
    
    print("\n🎉 SETUP COMPLETE!")
    print("=" * 50)
    print("✅ Playwright hotel scraper is ready to use")
    print("📝 Run the scraper with:")
    print("   python real_playwright_scraper.py")
    print("\n🚀 For testing on different locations:")
    print("   python test_playwright_scraper.py")

if __name__ == "__main__":
    main()