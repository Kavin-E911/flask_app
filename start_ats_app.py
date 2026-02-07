#!/usr/bin/env python3
"""
Flask ATS Resume Analysis System - Production Startup Script
Comprehensive ATS system with professional scoring and optimization
"""

import os
import sys
import logging
from datetime import datetime

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def start_ats_flask_app():
    """Start the ATS Flask application with proper configuration"""
    
    print("🚀 STARTING ATS RESUME ANALYSIS SYSTEM")
    print("=" * 60)
    print("📊 Professional ATS Scoring & Optimization Platform")
    print("⚡ Fast Analysis • 🎯 90+ Score Optimization • 🎨 Multi-Industry Templates")
    print("=" * 60)
    
    # Import Flask app
    try:
        from app import app
        logger.info("✅ Flask application imported successfully")
        
        # Check if ATS components are loaded
        from utils.ats_analyzer import ATSAnalyzer
        from utils.resume_template_generator import ResumeTemplateGenerator
        
        # Test components
        analyzer = ATSAnalyzer()
        generator = ResumeTemplateGenerator()
        
        logger.info("✅ ATS Analyzer loaded successfully")
        logger.info("✅ Resume Template Generator loaded successfully")
        
        print("\n🎯 ATS SYSTEM FEATURES READY:")
        print("✅ Professional ATS Scoring (0-100)")
        print("✅ Job Description Matching")
        print("✅ Quick 3-Second Compatibility Check")
        print("✅ Resume Optimization Templates")
        print("✅ Multi-Industry Support")
        print("✅ Real-time Recommendations")
        
        print("\n🌐 STARTING WEB SERVER...")
        print("📍 Application will be available at:")
        print("   🔗 http://localhost:5000")
        print("   🔗 http://localhost:5000/resume-analysis")
        print("   🔗 http://localhost:5000/api/quick_ats_check")
        print("\n⚡ Press Ctrl+C to stop the server")
        print("=" * 60)
        
        # Start the Flask development server
        app.run(
            host='0.0.0.0',
            port=5000,
            debug=True,
            threaded=True
        )
        
    except ImportError as e:
        logger.error(f"❌ Import error: {e}")
        print(f"\n❌ Error importing Flask application: {e}")
        print("🔧 Please ensure all dependencies are installed:")
        print("   pip install -r requirements.txt")
        return False
        
    except Exception as e:
        logger.error(f"❌ Startup error: {e}")
        print(f"\n❌ Error starting application: {e}")
        return False

if __name__ == "__main__":
    try:
        start_ats_flask_app()
    except KeyboardInterrupt:
        print("\n\n🛑 Server stopped by user")
        print("👋 Thank you for using the ATS Resume Analysis System!")
    except Exception as e:
        print(f"\n💥 Unexpected error: {e}")
        sys.exit(1)
