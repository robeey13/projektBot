#!/usr/bin/env python3
"""
Database update script - loads comprehensive CS2 skin database
"""

import os
import sys
from src.api_client import ApiClient, SkinDatabase

def main():
    print("🔄 CS2 Trade-Up Bot - Database Update")
    print("=" * 50)
    
    # Ensure data directory exists
    os.makedirs('data', exist_ok=True)
    
    try:
        # Initialize API client and database
        print("📝 Initializing API client...")
        api_client = ApiClient()
        
        print("📊 Initializing database...")
        skin_db = SkinDatabase('data/skins.db')
        
        print("\n🔄 Updating database with comprehensive skin data...")
        skin_db.update_database(api_client)
        
        print("\n📈 Generating database statistics...")
        all_skins = skin_db.get_all_skins()
        print(f"✅ Total skins loaded: {len(all_skins)}")
        
        # Group by collection
        collections = {}
        for skin in all_skins:
            if skin.collection not in collections:
                collections[skin.collection] = {'total': 0, 'by_rarity': {}}
            collections[skin.collection]['total'] += 1
            if skin.rarity not in collections[skin.collection]['by_rarity']:
                collections[skin.collection]['by_rarity'][skin.rarity] = 0
            collections[skin.collection]['by_rarity'][skin.rarity] += 1
        
        print(f"📦 Total collections: {len(collections)}")
        
        print("\n📊 Collection breakdown:")
        for collection, data in sorted(collections.items()):
            print(f"  📁 {collection}: {data['total']} skins")
            for rarity, count in sorted(data['by_rarity'].items()):
                print(f"    • {rarity}: {count}")
        
        # Group by rarity
        rarities = {}
        for skin in all_skins:
            if skin.rarity not in rarities:
                rarities[skin.rarity] = 0
            rarities[skin.rarity] += 1
        
        print("\n🎯 Rarity distribution:")
        for rarity, count in sorted(rarities.items()):
            print(f"  🎨 {rarity}: {count} skins")
        
        # Show price ranges
        prices = [skin.price for skin in all_skins]
        min_price = min(prices)
        max_price = max(prices)
        avg_price = sum(prices) / len(prices)
        
        print(f"\n💰 Price statistics:")
        print(f"  💵 Min price: ${min_price:.2f}")
        print(f"  💰 Max price: ${max_price:.2f}")
        print(f"  📊 Average price: ${avg_price:.2f}")
        
        skin_db.close()
        print("\n✅ Database update complete!")
        print("🎯 Ready for trade-up analysis!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
