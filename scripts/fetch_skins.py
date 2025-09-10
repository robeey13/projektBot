"""
Script to fetch and update the CS2 skin database.

This script downloads skin data from APIs and stores it locally for the bot to use.
"""

import os
import sys
from pathlib import Path

# Add src to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.api_client import ApiClient, SkinDatabase


def main():
    """Main function to fetch and update skin database."""
    print("CS2 Trade-Up Bot - Database Updater")
    print("=" * 40)
    
    try:
        # Initialize API client and database
        api_client = ApiClient()
        
        # Ensure data directory exists
        os.makedirs("data", exist_ok=True)
        
        # Initialize database
        skin_db = SkinDatabase("data/skins.db")
        
        print("Fetching skin data from API...")
        
        # Update database with fresh data
        skin_db.update_database(api_client)
        
        # Get statistics
        all_skins = skin_db.get_all_skins()
        collections = set(skin.collection for skin in all_skins)
        rarities = set(skin.rarity for skin in all_skins)
        
        print(f"\nDatabase updated successfully!")
        print(f"Total skins: {len(all_skins)}")
        print(f"Collections: {len(collections)}")
        print(f"Rarities: {len(rarities)}")
        
        print(f"\nCollections found:")
        for collection in sorted(collections):
            count = len([s for s in all_skins if s.collection == collection])
            print(f"  {collection}: {count} skins")
        
        print(f"\nRarities found:")
        for rarity in ["Consumer Grade", "Industrial Grade", "Mil-Spec", "Restricted", "Classified", "Covert"]:
            if rarity in rarities:
                count = len([s for s in all_skins if s.rarity == rarity])
                print(f"  {rarity}: {count} skins")
        
        # Save backup as JSON
        api_client.save_skin_database("data/skins_backup.json")
        print(f"\nBackup saved to data/skins_backup.json")
        
        skin_db.close()
        print("\nDatabase update complete!")
        
    except Exception as e:
        print(f"Error updating database: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
