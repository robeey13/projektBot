"""
Database Statistics and Management Script.

This script shows comprehensive statistics about the skin database
and allows for database updates and management.
"""

import os
import sys
from collections import Counter

# Add project root to path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

from src.api_client import ApiClient, SkinDatabase


def show_database_statistics():
    """Display comprehensive database statistics."""
    print("CS2 Trade-Up Bot - Database Statistics")
    print("=" * 50)
    
    try:
        # Load database
        skin_db = SkinDatabase("data/skins.db")
        all_skins = skin_db.get_all_skins()
        
        if not all_skins:
            print("❌ Database is empty. Please run database update first.")
            return
        
        print(f"📊 Total Skins: {len(all_skins)}")
        print()
        
        # Collection statistics
        collections = Counter(skin.collection for skin in all_skins)
        print(f"🗂️  Collections ({len(collections)}):")
        print("-" * 30)
        for collection, count in sorted(collections.items()):
            print(f"  {collection}: {count} skins")
        print()
        
        # Rarity statistics
        rarities = Counter(skin.rarity for skin in all_skins)
        print(f"⭐ Rarities ({len(rarities)}):")
        print("-" * 30)
        rarity_order = ["Consumer Grade", "Industrial Grade", "Mil-Spec", "Restricted", "Classified", "Covert"]
        for rarity in rarity_order:
            if rarity in rarities:
                count = rarities[rarity]
                percentage = (count / len(all_skins)) * 100
                print(f"  {rarity}: {count} skins ({percentage:.1f}%)")
        print()
        
        # Price statistics
        prices = [skin.price for skin in all_skins]
        print(f"💰 Price Statistics:")
        print("-" * 20)
        print(f"  Cheapest: ${min(prices):.2f}")
        print(f"  Most Expensive: ${max(prices):.2f}")
        print(f"  Average: ${sum(prices) / len(prices):.2f}")
        
        # Price ranges
        price_ranges = {
            "Under $1": len([p for p in prices if p < 1.0]),
            "$1 - $10": len([p for p in prices if 1.0 <= p < 10.0]),
            "$10 - $50": len([p for p in prices if 10.0 <= p < 50.0]),
            "$50 - $100": len([p for p in prices if 50.0 <= p < 100.0]),
            "$100+": len([p for p in prices if p >= 100.0])
        }
        
        print(f"\n📈 Price Distribution:")
        print("-" * 22)
        for range_name, count in price_ranges.items():
            percentage = (count / len(prices)) * 100
            print(f"  {range_name}: {count} skins ({percentage:.1f}%)")
        print()
        
        # Trade-up opportunities by rarity
        print(f"🔄 Trade-up Opportunities:")
        print("-" * 26)
        for i, rarity in enumerate(rarity_order[:-1]):  # Exclude Covert as input
            input_count = rarities.get(rarity, 0)
            output_rarity = rarity_order[i + 1]
            output_count = rarities.get(output_rarity, 0)
            
            if input_count >= 10:
                possible_trades = input_count // 10
                print(f"  {rarity} → {output_rarity}:")
                print(f"    Input skins: {input_count}")
                print(f"    Possible outcomes: {output_count}")
                print(f"    Max trade-ups: {possible_trades}")
        print()
        
        # Most expensive skins by rarity
        print(f"🏆 Most Expensive by Rarity:")
        print("-" * 31)
        for rarity in rarity_order:
            rarity_skins = [skin for skin in all_skins if skin.rarity == rarity]
            if rarity_skins:
                most_expensive = max(rarity_skins, key=lambda x: x.price)
                print(f"  {rarity}:")
                print(f"    {most_expensive.name} - ${most_expensive.price:.2f}")
        print()
        
        # Collections with best trade-up potential
        print(f"🎯 Best Collections for Trade-ups:")
        print("-" * 35)
        collection_potential = {}
        
        for collection in collections:
            collection_skins = [skin for skin in all_skins if skin.collection == collection]
            
            # Count skins by rarity in this collection
            collection_rarities = Counter(skin.rarity for skin in collection_skins)
            
            # Calculate potential
            potential_score = 0
            for i, rarity in enumerate(rarity_order[:-1]):
                input_count = collection_rarities.get(rarity, 0)
                output_count = collection_rarities.get(rarity_order[i + 1], 0)
                
                if input_count >= 1 and output_count >= 1:
                    potential_score += input_count * output_count
            
            if potential_score > 0:
                collection_potential[collection] = potential_score
        
        # Show top 10 collections
        top_collections = sorted(collection_potential.items(), key=lambda x: x[1], reverse=True)[:10]
        for i, (collection, score) in enumerate(top_collections, 1):
            collection_skins = [skin for skin in all_skins if skin.collection == collection]
            collection_rarities = len(set(skin.rarity for skin in collection_skins))
            print(f"  {i:2d}. {collection}")
            print(f"      Skins: {len(collection_skins)}, Rarities: {collection_rarities}, Score: {score}")
        
        skin_db.close()
        
    except Exception as e:
        print(f"❌ Error: {e}")


def update_database():
    """Update the database with fresh skin data."""
    print("\nUpdating Database...")
    print("=" * 20)
    
    try:
        api_client = ApiClient()
        skin_db = SkinDatabase("data/skins.db")
        
        print("Fetching comprehensive skin data...")
        skin_db.update_database(api_client)
        
        print("✅ Database updated successfully!")
        skin_db.close()
        
    except Exception as e:
        print(f"❌ Update failed: {e}")


def main():
    """Main function."""
    if len(sys.argv) > 1 and sys.argv[1] == "--update":
        update_database()
    
    show_database_statistics()
    
    print("\nNext Steps:")
    print("- Run 'python quick_search.py' to find profitable trade-ups")
    print("- Run 'python auto_bot.py' for custom search parameters")
    print("- Run 'python database_stats.py --update' to refresh the database")


if __name__ == "__main__":
    main()
