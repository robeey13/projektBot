"""
Configuration settings for CS2 Trade-Up Bot.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """Application configuration class."""
    
    # API Configuration
    API_KEY = os.getenv('CS2_API_KEY')
    
    # Database Configuration
    DATABASE_PATH = os.getenv('DATABASE_PATH', 'data/skins.db')
    CACHE_DURATION = int(os.getenv('CACHE_DURATION', 300))
    
    # Steam Market Configuration
    STEAM_FEE = float(os.getenv('STEAM_FEE', 0.13))
    
    # Application Configuration
    DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'
    
    # API URLs (for future use with real APIs)
    CSGOSKINS_API_URL = "https://api.csgoskins.gg"
    PRICEMPIRE_API_URL = "https://api.pricempire.com"
    SKINSNIPE_API_URL = "https://api.skinsnipe.com"


# Create a global config instance
config = Config()
