#!/usr/bin/env python3
"""
Quick start script for CU FAQ Backend
"""

import subprocess
import sys
import os
import time

def start_backend():
    """Start the FAQ backend server"""
    print("🚀 Starting Chandigarh University FAQ Backend...")
    
    try:
        # Check if required files exist
        if not os.path.exists('app.py'):
            print("❌ app.py not found. Make sure you're in the correct directory.")
            return False
        
        # Start the Flask server
        print("📡 Starting server on http://localhost:5000")
        print("✅ Backend will be ready in a few seconds...")
        print("🔗 API Base URL: http://localhost:5000")
        print("\n📋 Available Endpoints:")
        print("   GET  /health - Health check")
        print("   GET  /faq?query=<question> - Get FAQ answers")
        print("   GET  /categories - List all categories")
        
        print("\n💡 Test the API:")
        print("   Open browser: http://localhost:5000/health")
        print("   Or try: curl \"http://localhost:5000/faq?query=admission process\"")
        
        print("\n⏹️  Press Ctrl+C to stop the server")
        print("="*60)
        
        # Run the Flask app
        subprocess.run([sys.executable, 'app.py'])
        
    except KeyboardInterrupt:
        print("\n👋 Backend server stopped.")
        return True
    except Exception as e:
        print(f"❌ Error starting backend: {e}")
        return False

if __name__ == "__main__":
    start_backend()
