#!/usr/bin/env python3
"""
Startup script for Chandigarh University FAQ Backend System
"""

import subprocess
import sys
import os
import time
import json
from datetime import datetime

def print_banner():
    """Print startup banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║          CHANDIGARH UNIVERSITY FAQ BACKEND SYSTEM           ║
    ║                                                              ║
    ║  🎓 Dynamic FAQ Generator with AI Integration               ║
    ║  🔍 Smart Search & Question Matching                        ║
    ║  🌐 RESTful API for Frontend Integration                    ║
    ║  📚 Automated Web Scraping & Data Collection               ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def check_environment():
    """Check if environment is properly set up"""
    print("🔧 Checking Environment Setup...")
    
    # Check Python version
    python_version = sys.version_info
    if python_version.major == 3 and python_version.minor >= 8:
        print(f"✅ Python {python_version.major}.{python_version.minor}.{python_version.micro}")
    else:
        print("❌ Python 3.8+ required")
        return False
    
    # Check required files
    required_files = ['app.py', 'database.py', 'scraper.py', 'ai_service.py', 'requirements.txt']
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ Missing {file}")
            return False
    
    # Check .env file
    if os.path.exists('.env'):
        print("✅ .env file found")
    else:
        print("⚠️  .env file not found - AI features may not work")
    
    return True

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing Dependencies...")
    
    try:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'], 
                      capture_output=True, check=True)
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def initialize_database():
    """Initialize the FAQ database"""
    print("🗄️ Initializing Database...")
    
    try:
        from database import FAQDatabase
        from scraper import populate_sample_data
        
        db = FAQDatabase()
        
        if len(db.get_all_faqs()) == 0:
            populate_sample_data(db)
            print("✅ Sample data added to database")
        else:
            print(f"✅ Database already has {len(db.get_all_faqs())} FAQs")
        
        return True
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
        return False

def show_api_endpoints():
    """Display available API endpoints"""
    print("📡 API Endpoints Available:")
    endpoints = [
        ("GET  /health", "Health check"),
        ("GET  /faq?query=<question>", "Get FAQ answer"),
        ("POST /faq", "Add new FAQ"),
        ("GET  /categories", "Get all categories"),
        ("GET  /categories/<cat>/faqs", "Get FAQs by category"),
        ("GET  /admin/stats", "Database statistics"),
        ("POST /admin/scrape", "Trigger data scraping (auth required)")
    ]
    
    for endpoint, description in endpoints:
        print(f"   {endpoint:30} - {description}")
    print()

def show_usage_examples():
    """Show example API calls"""
    print("💡 Example API Calls:")
    examples = [
        'curl "http://localhost:5000/health"',
        'curl "http://localhost:5000/faq?query=admission process"',
        'curl "http://localhost:5000/categories"',
        'curl -X POST http://localhost:5000/faq -H "Content-Type: application/json" -d \'{"category":"Test","question":"Sample?","answer":"Sample answer","source":"Manual"}\''
    ]
    
    for example in examples:
        print(f"   {example}")
    print()

def create_status_file():
    """Create a status file with system information"""
    status = {
        "system": "Chandigarh University FAQ Backend",
        "status": "running",
        "started_at": datetime.now().isoformat(),
        "server_url": "http://localhost:5000",
        "features": [
            "Dynamic FAQ Search",
            "AI-Powered Answers",
            "Web Scraping",
            "RESTful API",
            "Category Organization"
        ]
    }
    
    with open('system_status.json', 'w') as f:
        json.dump(status, f, indent=2)
    
    print("📊 System status saved to system_status.json")

def main():
    """Main startup function"""
    print_banner()
    
    # Check environment
    if not check_environment():
        print("\n❌ Environment check failed. Please fix the issues and try again.")
        sys.exit(1)
    
    # Install dependencies (if needed)
    print("\n" + "="*60)
    install_dependencies()
    
    # Initialize database
    print("\n" + "="*60)
    initialize_database()
    
    # Show system information
    print("\n" + "="*60)
    show_api_endpoints()
    show_usage_examples()
    
    # Create status file
    create_status_file()
    
    print("="*60)
    print("🚀 SYSTEM READY!")
    print("\n📋 Next Steps:")
    print("1. The FAQ system is initialized and ready")
    print("2. To start the server, run: python app.py")
    print("3. Server will be available at: http://localhost:5000")
    print("4. Test with API calls shown above")
    print("5. Check system_status.json for current status")
    
    print("\n🔧 Configuration:")
    print("- To enable AI features: Set OPENAI_API_KEY in .env file")
    print("- To scrape live data: Use /admin/scrape endpoint")
    print("- To add custom FAQs: Use POST /faq endpoint")
    
    print("\n✨ Features:")
    print("- ✅ Smart FAQ search with fuzzy matching")
    print("- ✅ AI-powered answer generation")
    print("- ✅ Automatic categorization")
    print("- ✅ RESTful API with CORS support")
    print("- ✅ Web scraping capabilities")
    print("- ✅ Input sanitization & security")
    
    print(f"\n🎓 Chandigarh University FAQ Backend v1.0 - Ready to serve!")

if __name__ == "__main__":
    main()
