"""
API client for fetching CS2 skin data and market prices.

This module handles all external API interactions for retrieving skin information
and real-time market pricing data.
"""

import requests
import json
import time
import os
from typing import List, Dict, Optional
from dataclasses import asdict
from tinydb import TinyDB, Query
from .tradeup import Skin
from .extended_skins import get_extended_skin_database


class ApiClient:
    """Handles API interactions for CS2 skin data and pricing."""
    
    def __init__(self, api_key: str = None, cache_duration: int = 300):
        """
        Initialize the API client.
        
        Args:
            api_key: API key for the pricing service
            cache_duration: Cache duration in seconds (default 5 minutes)
        """
        self.api_key = api_key or os.getenv('CS2_API_KEY')
        self.cache_duration = cache_duration
        self.cache = {}
        self.session = requests.Session()
        
        # Set up headers
        if self.api_key:
            self.session.headers.update({'Authorization': f'Bearer {self.api_key}'})
    
    def _is_cache_valid(self, key: str) -> bool:
        """Check if cached data is still valid."""
        if key not in self.cache:
            return False
        return time.time() - self.cache[key]['timestamp'] < self.cache_duration
    
    def _get_cached_data(self, key: str):
        """Get data from cache if valid."""
        if self._is_cache_valid(key):
            return self.cache[key]['data']
        return None
    
    def _cache_data(self, key: str, data):
        """Cache data with timestamp."""
        self.cache[key] = {
            'data': data,
            'timestamp': time.time()
        }
    
    def fetch_skin_database(self) -> List[Skin]:
        """
        Fetch the complete CS2 skin database.
        
        This includes all major collections and skins eligible for trade-ups.
        In production, this would connect to Steam Market API or CS2 skin databases.
        
        Returns:
            List of all CS2 skins eligible for trade-ups
        """
        cache_key = "skin_database"
        cached_data = self._get_cached_data(cache_key)
        if cached_data:
            return [Skin(**skin_data) for skin_data in cached_data]
        
        # Comprehensive CS2 skin database with realistic market prices
        comprehensive_skins = [
            # ========== DUST2 COLLECTION ==========
            {"name": "AK-47 | Redline", "collection": "Dust2 Collection", "rarity": "Classified", 
             "min_float": 0.1, "max_float": 0.7, "price": 45.50},
            {"name": "M4A4 | Radiation Hazard", "collection": "Dust2 Collection", "rarity": "Restricted", 
             "min_float": 0.06, "max_float": 0.8, "price": 12.80},
            {"name": "Desert Eagle | Conspiracy", "collection": "Dust2 Collection", "rarity": "Restricted", 
             "min_float": 0.0, "max_float": 1.0, "price": 8.90},
            {"name": "Glock-18 | Brass", "collection": "Dust2 Collection", "rarity": "Mil-Spec", 
             "min_float": 0.0, "max_float": 1.0, "price": 0.85},
            {"name": "P250 | Bone Mask", "collection": "Dust2 Collection", "rarity": "Mil-Spec", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.65},
            {"name": "USP-S | Forest Leaves", "collection": "Dust2 Collection", "rarity": "Industrial Grade", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.15},
            {"name": "M249 | Contrast Spray", "collection": "Dust2 Collection", "rarity": "Industrial Grade", 
             "min_float": 0.0, "max_float": 1.0, "price": 0.12},
            {"name": "Nova | Walnut", "collection": "Dust2 Collection", "rarity": "Consumer Grade", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.08},
            
            # ========== MIRAGE COLLECTION ==========
            {"name": "AWP | Sun in Leo", "collection": "Mirage Collection", "rarity": "Classified", 
             "min_float": 0.0, "max_float": 1.0, "price": 12.50},
            {"name": "MAC-10 | Rangeen", "collection": "Mirage Collection", "rarity": "Restricted", 
             "min_float": 0.0, "max_float": 1.0, "price": 3.20},
            {"name": "Negev | CaliCamo", "collection": "Mirage Collection", "rarity": "Restricted", 
             "min_float": 0.06, "max_float": 0.8, "price": 2.80},
            {"name": "MP9 | Hot Rod", "collection": "Mirage Collection", "rarity": "Mil-Spec", 
             "min_float": 0.0, "max_float": 0.08, "price": 1.45},
            {"name": "MAG-7 | Heat", "collection": "Mirage Collection", "rarity": "Mil-Spec", 
             "min_float": 0.0, "max_float": 1.0, "price": 0.90},
            {"name": "Nova | Predator", "collection": "Mirage Collection", "rarity": "Industrial Grade", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.18},
            {"name": "XM1014 | Blue Spruce", "collection": "Mirage Collection", "rarity": "Industrial Grade", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.14},
            {"name": "UMP-45 | Urban DDPAT", "collection": "Mirage Collection", "rarity": "Consumer Grade", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.09},
            
            # ========== INFERNO COLLECTION ==========
            {"name": "AK-47 | Emerald Pinstripe", "collection": "Inferno Collection", "rarity": "Classified", 
             "min_float": 0.0, "max_float": 1.0, "price": 18.75},
            {"name": "Galil AR | Orange DDPAT", "collection": "Inferno Collection", "rarity": "Restricted", 
             "min_float": 0.06, "max_float": 0.8, "price": 4.20},
            {"name": "FAMAS | ZX Spectron", "collection": "Inferno Collection", "rarity": "Restricted", 
             "min_float": 0.0, "max_float": 1.0, "price": 3.50},
            {"name": "P90 | Fallout Warning", "collection": "Inferno Collection", "rarity": "Mil-Spec", 
             "min_float": 0.06, "max_float": 0.8, "price": 1.20},
            {"name": "Tec-9 | Urban DDPAT", "collection": "Inferno Collection", "rarity": "Mil-Spec", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.75},
            {"name": "FAMAS | Colony", "collection": "Inferno Collection", "rarity": "Industrial Grade", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.22},
            {"name": "Sawed-Off | Sage Spray", "collection": "Inferno Collection", "rarity": "Industrial Grade", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.16},
            {"name": "G3SG1 | Desert Storm", "collection": "Inferno Collection", "rarity": "Consumer Grade", 
             "min_float": 0.0, "max_float": 1.0, "price": 0.10},
            
            # ========== CACHE COLLECTION ==========
            {"name": "M4A1-S | Hot Rod", "collection": "Cache Collection", "rarity": "Classified", 
             "min_float": 0.0, "max_float": 0.08, "price": 35.80},
            {"name": "Five-SeveN | Case Hardened", "collection": "Cache Collection", "rarity": "Restricted", 
             "min_float": 0.0, "max_float": 1.0, "price": 6.50},
            {"name": "USP-S | Business Class", "collection": "Cache Collection", "rarity": "Restricted", 
             "min_float": 0.0, "max_float": 1.0, "price": 5.20},
            {"name": "MP7 | Armor Core", "collection": "Cache Collection", "rarity": "Mil-Spec", 
             "min_float": 0.0, "max_float": 1.0, "price": 1.80},
            {"name": "P2000 | Silver", "collection": "Cache Collection", "rarity": "Mil-Spec", 
             "min_float": 0.0, "max_float": 1.0, "price": 1.10},
            {"name": "SCAR-20 | Grotto", "collection": "Cache Collection", "rarity": "Industrial Grade", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.28},
            {"name": "Dual Berettas | Briar", "collection": "Cache Collection", "rarity": "Industrial Grade", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.20},
            {"name": "M249 | Contrast Spray", "collection": "Cache Collection", "rarity": "Consumer Grade", 
             "min_float": 0.0, "max_float": 1.0, "price": 0.11},
            
            # ========== COBBLESTONE COLLECTION ==========
            {"name": "AWP | Dragon Lore", "collection": "Cobblestone Collection", "rarity": "Covert", 
             "min_float": 0.0, "max_float": 0.7, "price": 8500.00},
            {"name": "M4A1-S | Master Piece", "collection": "Cobblestone Collection", "rarity": "Classified", 
             "min_float": 0.0, "max_float": 1.0, "price": 125.50},
            {"name": "CZ75-Auto | Chalice", "collection": "Cobblestone Collection", "rarity": "Restricted", 
             "min_float": 0.0, "max_float": 1.0, "price": 8.90},
            {"name": "UMP-45 | Indigo", "collection": "Cobblestone Collection", "rarity": "Restricted", 
             "min_float": 0.0, "max_float": 1.0, "price": 6.20},
            {"name": "Dual Berettas | Cobalt Quartz", "collection": "Cobblestone Collection", "rarity": "Mil-Spec", 
             "min_float": 0.0, "max_float": 1.0, "price": 2.80},
            {"name": "Nova | Green Apple", "collection": "Cobblestone Collection", "rarity": "Mil-Spec", 
             "min_float": 0.0, "max_float": 1.0, "price": 1.95},
            {"name": "MAG-7 | Silver", "collection": "Cobblestone Collection", "rarity": "Industrial Grade", 
             "min_float": 0.0, "max_float": 1.0, "price": 0.45},
            {"name": "Sawed-Off | Rust Coat", "collection": "Cobblestone Collection", "rarity": "Industrial Grade", 
             "min_float": 0.4, "max_float": 1.0, "price": 0.32},
            {"name": "P90 | Storm", "collection": "Cobblestone Collection", "rarity": "Consumer Grade", 
             "min_float": 0.0, "max_float": 1.0, "price": 0.15},
            
            # ========== OVERPASS COLLECTION ==========
            {"name": "M4A1-S | Icarus Fell", "collection": "Overpass Collection", "rarity": "Classified", 
             "min_float": 0.0, "max_float": 0.1, "price": 85.20},
            {"name": "XM1014 | Teclu Burner", "collection": "Overpass Collection", "rarity": "Restricted", 
             "min_float": 0.0, "max_float": 1.0, "price": 9.50},
            {"name": "FAMAS | Neural Net", "collection": "Overpass Collection", "rarity": "Restricted", 
             "min_float": 0.0, "max_float": 1.0, "price": 7.80},
            {"name": "SG 553 | Aerial", "collection": "Overpass Collection", "rarity": "Mil-Spec", 
             "min_float": 0.0, "max_float": 1.0, "price": 2.40},
            {"name": "SSG 08 | Detour", "collection": "Overpass Collection", "rarity": "Mil-Spec", 
             "min_float": 0.0, "max_float": 1.0, "price": 1.85},
            {"name": "MP7 | Anodized Navy", "collection": "Overpass Collection", "rarity": "Industrial Grade", 
             "min_float": 0.0, "max_float": 1.0, "price": 0.38},
            {"name": "Negev | Nuclear Waste", "collection": "Overpass Collection", "rarity": "Industrial Grade", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.30},
            {"name": "PP-Bizon | Rust Coat", "collection": "Overpass Collection", "rarity": "Consumer Grade", 
             "min_float": 0.4, "max_float": 1.0, "price": 0.12},
            
            # ========== TRAIN COLLECTION ==========
            {"name": "AK-47 | Jet Set", "collection": "Train Collection", "rarity": "Classified", 
             "min_float": 0.0, "max_float": 1.0, "price": 28.50},
            {"name": "Mag-7 | Bulldozer", "collection": "Train Collection", "rarity": "Restricted", 
             "min_float": 0.0, "max_float": 1.0, "price": 4.80},
            {"name": "R8 Revolver | Amber Fade", "collection": "Train Collection", "rarity": "Restricted", 
             "min_float": 0.0, "max_float": 0.4, "price": 3.90},
            {"name": "Tec-9 | Trains", "collection": "Train Collection", "rarity": "Mil-Spec", 
             "min_float": 0.0, "max_float": 1.0, "price": 1.60},
            {"name": "P250 | Boreal Forest", "collection": "Train Collection", "rarity": "Mil-Spec", 
             "min_float": 0.06, "max_float": 0.8, "price": 1.25},
            {"name": "UMP-45 | Facility Dark", "collection": "Train Collection", "rarity": "Industrial Grade", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.42},
            {"name": "Sawed-Off | Yorick", "collection": "Train Collection", "rarity": "Industrial Grade", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.35},
            {"name": "M249 | Shipping Forecast", "collection": "Train Collection", "rarity": "Consumer Grade", 
             "min_float": 0.0, "max_float": 1.0, "price": 0.18},
            
            # ========== VERTIGO COLLECTION ==========
            {"name": "AK-47 | Bloodsport", "collection": "Vertigo Collection", "rarity": "Covert", 
             "min_float": 0.0, "max_float": 1.0, "price": 185.50},
            {"name": "USP-S | Cortex", "collection": "Vertigo Collection", "rarity": "Classified", 
             "min_float": 0.0, "max_float": 1.0, "price": 22.80},
            {"name": "MP5-SD | Gauss", "collection": "Vertigo Collection", "rarity": "Restricted", 
             "min_float": 0.0, "max_float": 1.0, "price": 8.20},
            {"name": "G3SG1 | Stinger", "collection": "Vertigo Collection", "rarity": "Restricted", 
             "min_float": 0.0, "max_float": 1.0, "price": 6.50},
            {"name": "XM1014 | Incinegator", "collection": "Vertigo Collection", "rarity": "Mil-Spec", 
             "min_float": 0.0, "max_float": 1.0, "price": 2.90},
            {"name": "Five-SeveN | Capillary", "collection": "Vertigo Collection", "rarity": "Mil-Spec", 
             "min_float": 0.0, "max_float": 1.0, "price": 2.15},
            {"name": "Dual Berettas | Ventilators", "collection": "Vertigo Collection", "rarity": "Industrial Grade", 
             "min_float": 0.0, "max_float": 1.0, "price": 0.58},
            {"name": "PP-Bizon | Harvester", "collection": "Vertigo Collection", "rarity": "Industrial Grade", 
             "min_float": 0.0, "max_float": 1.0, "price": 0.48},
            {"name": "SCAR-20 | Torn", "collection": "Vertigo Collection", "rarity": "Consumer Grade", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.22},
            
            # ========== ANCIENT COLLECTION ==========
            {"name": "AK-47 | Gold Arabesque", "collection": "Ancient Collection", "rarity": "Covert", 
             "min_float": 0.0, "max_float": 1.0, "price": 220.00},
            {"name": "M4A4 | Tempest", "collection": "Ancient Collection", "rarity": "Classified", 
             "min_float": 0.0, "max_float": 1.0, "price": 45.60},
            {"name": "P90 | Vent Rush", "collection": "Ancient Collection", "rarity": "Restricted", 
             "min_float": 0.0, "max_float": 1.0, "price": 12.80},
            {"name": "Galil AR | Sandstorm", "collection": "Ancient Collection", "rarity": "Restricted", 
             "min_float": 0.06, "max_float": 0.8, "price": 8.90},
            {"name": "P2000 | Gnarled", "collection": "Ancient Collection", "rarity": "Mil-Spec", 
             "min_float": 0.0, "max_float": 1.0, "price": 3.50},
            {"name": "Nova | Windblown", "collection": "Ancient Collection", "rarity": "Mil-Spec", 
             "min_float": 0.0, "max_float": 1.0, "price": 2.80},
            {"name": "MAG-7 | Ancient", "collection": "Ancient Collection", "rarity": "Industrial Grade", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.68},
            {"name": "MP9 | Goo", "collection": "Ancient Collection", "rarity": "Industrial Grade", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.55},
            {"name": "Negev | Prototype", "collection": "Ancient Collection", "rarity": "Consumer Grade", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.25},
            
            # ========== NUKE COLLECTION ==========
            {"name": "AK-47 | Fuel Injector", "collection": "Nuke Collection", "rarity": "Covert", 
             "min_float": 0.0, "max_float": 1.0, "price": 165.80},
            {"name": "M4A4 | Radiation Hazard", "collection": "Nuke Collection", "rarity": "Classified", 
             "min_float": 0.06, "max_float": 0.8, "price": 38.50},
            {"name": "Desert Eagle | Oxide Blaze", "collection": "Nuke Collection", "rarity": "Restricted", 
             "min_float": 0.0, "max_float": 1.0, "price": 15.20},
            {"name": "FAMAS | Rapid Eye Movement", "collection": "Nuke Collection", "rarity": "Restricted", 
             "min_float": 0.0, "max_float": 1.0, "price": 11.80},
            {"name": "MAC-10 | Nuclear Garden", "collection": "Nuke Collection", "rarity": "Mil-Spec", 
             "min_float": 0.0, "max_float": 1.0, "price": 4.20},
            {"name": "MP7 | Motherboard", "collection": "Nuke Collection", "rarity": "Mil-Spec", 
             "min_float": 0.0, "max_float": 1.0, "price": 3.50},
            {"name": "R8 Revolver | Survivalist", "collection": "Nuke Collection", "rarity": "Industrial Grade", 
             "min_float": 0.0, "max_float": 1.0, "price": 0.85},
            {"name": "SSG 08 | Necropos", "collection": "Nuke Collection", "rarity": "Industrial Grade", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.72},
            {"name": "SG 553 | Fallout Warning", "collection": "Nuke Collection", "rarity": "Consumer Grade", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.28},
            
            # ========== ANUBIS COLLECTION ==========
            {"name": "AK-47 | Pharaoh", "collection": "Anubis Collection", "rarity": "Covert", 
             "min_float": 0.0, "max_float": 1.0, "price": 195.50},
            {"name": "M4A1-S | Emphorosaur-S", "collection": "Anubis Collection", "rarity": "Classified", 
             "min_float": 0.0, "max_float": 1.0, "price": 52.80},
            {"name": "AWP | Acheron", "collection": "Anubis Collection", "rarity": "Restricted", 
             "min_float": 0.0, "max_float": 1.0, "price": 18.90},
            {"name": "P250 | Cassette", "collection": "Anubis Collection", "rarity": "Restricted", 
             "min_float": 0.0, "max_float": 1.0, "price": 12.50},
            {"name": "Tec-9 | Fubar", "collection": "Anubis Collection", "rarity": "Mil-Spec", 
             "min_float": 0.0, "max_float": 1.0, "price": 4.80},
            {"name": "CZ75-Auto | Distressed", "collection": "Anubis Collection", "rarity": "Mil-Spec", 
             "min_float": 0.06, "max_float": 0.8, "price": 3.90},
            {"name": "UMP-45 | Roadblock", "collection": "Anubis Collection", "rarity": "Industrial Grade", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.95},
            {"name": "XM1014 | Oxide Red", "collection": "Anubis Collection", "rarity": "Industrial Grade", 
             "min_float": 0.0, "max_float": 1.0, "price": 0.78},
            {"name": "Negev | Prototype", "collection": "Anubis Collection", "rarity": "Consumer Grade", 
             "min_float": 0.06, "max_float": 0.8, "price": 0.32},
        ]
        
        # Add extended skin database
        extended_skins = get_extended_skin_database()
        comprehensive_skins.extend(extended_skins)
        
        skins = [Skin(**skin_data) for skin_data in comprehensive_skins]
        self._cache_data(cache_key, comprehensive_skins)
        
        print(f"✅ Loaded {len(skins)} skins from comprehensive database")
        print(f"📊 Collections: {len(set(skin.collection for skin in skins))}")
        print(f"🎯 Rarities: {len(set(skin.rarity for skin in skins))}")
        
        return skins
    
    def get_skin_price(self, skin_name: str) -> Optional[float]:
        """
        Get the current market price for a specific skin.
        
        Args:
            skin_name: Name of the skin
            
        Returns:
            Current market price or None if not found
        """
        cache_key = f"price_{skin_name}"
        cached_price = self._get_cached_data(cache_key)
        if cached_price is not None:
            return cached_price
        
        # Mock implementation - replace with actual API call
        # In reality, you would make an API call to get real-time prices
        
        # For demonstration, we'll use the static prices from our mock database
        skins = self.fetch_skin_database()
        for skin in skins:
            if skin.name == skin_name:
                price = skin.price
                self._cache_data(cache_key, price)
                return price
        
        return None
    
    def get_multiple_prices(self, skin_names: List[str]) -> Dict[str, float]:
        """
        Get prices for multiple skins efficiently.
        
        Args:
            skin_names: List of skin names
            
        Returns:
            Dictionary mapping skin names to prices
        """
        prices = {}
        uncached_skins = []
        
        # Check cache first
        for skin_name in skin_names:
            cache_key = f"price_{skin_name}"
            cached_price = self._get_cached_data(cache_key)
            if cached_price is not None:
                prices[skin_name] = cached_price
            else:
                uncached_skins.append(skin_name)
        
        # Fetch uncached prices
        if uncached_skins:
            # In a real implementation, you would make batch API calls here
            for skin_name in uncached_skins:
                price = self.get_skin_price(skin_name)
                if price is not None:
                    prices[skin_name] = price
        
        return prices
    
    def save_skin_database(self, filepath: str):
        """
        Save the skin database to a local file.
        
        Args:
            filepath: Path to save the database
        """
        skins = self.fetch_skin_database()
        
        # Save as JSON
        if filepath.endswith('.json'):
            with open(filepath, 'w') as f:
                json.dump([asdict(skin) for skin in skins], f, indent=2)
        
        # Save as TinyDB
        elif filepath.endswith('.db'):
            db = TinyDB(filepath)
            skins_table = db.table('skins')
            skins_table.truncate()  # Clear existing data
            skins_table.insert_multiple([asdict(skin) for skin in skins])
            db.close()
    
    def load_skin_database(self, filepath: str) -> List[Skin]:
        """
        Load the skin database from a local file.
        
        Args:
            filepath: Path to the database file
            
        Returns:
            List of Skin objects
        """
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Database file not found: {filepath}")
        
        # Load from JSON
        if filepath.endswith('.json'):
            with open(filepath, 'r') as f:
                skin_data = json.load(f)
                return [Skin(**data) for data in skin_data]
        
        # Load from TinyDB
        elif filepath.endswith('.db'):
            db = TinyDB(filepath)
            skins_table = db.table('skins')
            skin_data = skins_table.all()
            db.close()
            return [Skin(**data) for data in skin_data]
        
        else:
            raise ValueError("Unsupported file format. Use .json or .db")


class SkinDatabase:
    """Local skin database manager."""
    
    def __init__(self, db_path: str = "data/skins.db"):
        """
        Initialize the skin database.
        
        Args:
            db_path: Path to the database file
        """
        self.db_path = db_path
        self.db = TinyDB(db_path)
        self.skins_table = self.db.table('skins')
    
    def update_database(self, api_client: ApiClient):
        """Update the local database with fresh data from API."""
        skins = api_client.fetch_skin_database()
        
        # Clear and update database
        self.skins_table.truncate()
        self.skins_table.insert_multiple([asdict(skin) for skin in skins])
        
        print(f"Database updated with {len(skins)} skins")
    
    def get_all_skins(self) -> List[Skin]:
        """Get all skins from the local database."""
        skin_data = self.skins_table.all()
        return [Skin(**data) for data in skin_data]
    
    def get_skins_by_collection(self, collection: str) -> List[Skin]:
        """Get skins from a specific collection."""
        Skin_query = Query()
        skin_data = self.skins_table.search(Skin_query.collection == collection)
        return [Skin(**data) for data in skin_data]
    
    def get_skins_by_rarity(self, rarity: str) -> List[Skin]:
        """Get skins of a specific rarity."""
        Skin_query = Query()
        skin_data = self.skins_table.search(Skin_query.rarity == rarity)
        return [Skin(**data) for data in skin_data]
    
    def find_skin(self, name: str) -> Optional[Skin]:
        """Find a specific skin by name."""
        Skin_query = Query()
        skin_data = self.skins_table.search(Skin_query.name == name)
        if skin_data:
            return Skin(**skin_data[0])
        return None
    
    def close(self):
        """Close the database connection."""
        self.db.close()
