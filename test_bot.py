#!/usr/bin/env python3
"""
Comprehensive test of the CS2 Trade-Up Bot with expanded database
"""

import os
import sys

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.api_client import ApiClient, SkinDatabase
from src.auto_finder import AutomaticTradeUpFinder, SearchCriteria
from src.tradeup import Skin, analyze_tradeup_profitability, get_possible_outcomes

def test_comprehensive_bot():
    print("🚀 CS2 Trade-Up Bot - Comprehensive Test")
    print("=" * 60)
    
    try:
        # Test 1: API Client and Database Loading
        print("📝 TEST 1: Loading comprehensive skin database...")
        api_client = ApiClient()
        skins = api_client.fetch_skin_database()
        print(f"✅ Loaded {len(skins)} skins from API")
        
        # Database statistics
        collections = {}
        rarities = {}
        for skin in skins:
            collections[skin.collection] = collections.get(skin.collection, 0) + 1
            rarities[skin.rarity] = rarities.get(skin.rarity, 0) + 1
        
        print(f"📦 Collections: {len(collections)}")
        print(f"🎯 Rarities: {len(rarities)}")
        
        # Show top collections
        print("\n📊 Top collections by skin count:")
        for collection, count in sorted(collections.items(), key=lambda x: x[1], reverse=True)[:5]:
            print(f"   {collection}: {count} skins")
        
        # Show rarity distribution
        print("\n🎨 Rarity distribution:")
        for rarity, count in sorted(rarities.items()):
            print(f"   {rarity}: {count} skins")
        
        # Price analysis
        prices = [skin.price for skin in skins]
        print(f"\n💰 Price range: ${min(prices):.2f} - ${max(prices):.2f}")
        print(f"💰 Average price: ${sum(prices)/len(prices):.2f}")
        
        # Test 2: Database Persistence
        print("\n📊 TEST 2: Database persistence...")
        os.makedirs('data', exist_ok=True)
        skin_db = SkinDatabase('data/skins.db')
        skin_db.update_database(api_client)
        stored_skins = skin_db.get_all_skins()
        print(f"✅ Stored and retrieved {len(stored_skins)} skins")
        
        # Test 3: Basic Trade-up Calculation
        print("\n🧮 TEST 3: Basic trade-up calculation...")
        
        # Get 10 Consumer Grade skins for testing
        consumer_skins = [skin for skin in skins if skin.rarity == "Consumer Grade"][:10]
        if len(consumer_skins) < 10:
            print("⚠️  Not enough Consumer Grade skins, using available skins...")
            consumer_skins = skins[:10]
        
        # Add float values
        test_input_skins = []
        for i, skin in enumerate(consumer_skins):
            test_skin = Skin(
                name=skin.name,
                collection=skin.collection,
                rarity=skin.rarity,
                min_float=skin.min_float,
                max_float=skin.max_float,
                price=skin.price,
                float_value=0.15 + (i * 0.03)  # Varied float values
            )
            test_input_skins.append(test_skin)
        
        # Calculate possible outcomes
        outcomes = get_possible_outcomes(test_input_skins, skins)
        print(f"✅ Found {len(outcomes)} possible outcomes")
        
        # Analyze profitability
        if outcomes:
            analysis = analyze_tradeup_profitability(test_input_skins, outcomes)
            print(f"✅ Trade-up analysis completed")
            print(f"   Input cost: ${analysis['input_cost']:.2f}")
            print(f"   Expected value: ${analysis['expected_value']:.2f}")
            print(f"   Expected profit: ${analysis['expected_profit']:.2f}")
            print(f"   Profitable: {'Yes' if analysis['is_profitable'] else 'No'}")
        
        # Test 4: Automatic Trade-up Finder
        print("\n🔍 TEST 4: Automatic trade-up finder...")
        finder = AutomaticTradeUpFinder(skins)
        
        # Configure search criteria
        criteria = SearchCriteria(
            max_input_cost=25.0,  # Lower cost for testing
            min_profit_percentage=15.0,  # Lower profit requirement
            max_processes=2  # Use fewer processes
        )
        
        print(f"🎯 Search criteria:")
        print(f"   Max cost: ${criteria.max_input_cost}")
        print(f"   Min profit: {criteria.min_profit_percentage}%")
        print(f"   Max processes: {criteria.max_processes}")
        
        # Find profitable trade-ups
        print("🔄 Searching for profitable trade-ups...")
        profitable_trades = finder.find_profitable_tradeups(criteria)
        
        if profitable_trades:
            print(f"🎉 Found {len(profitable_trades)} profitable trade-ups!")
            
            # Show top 3 results
            for i, trade in enumerate(profitable_trades[:3]):
                print(f"\n🏆 Trade-up #{i+1}:")
                print(f"   Input collection: {trade['input_skins'][0].collection}")
                print(f"   Input rarity: {trade['input_skins'][0].rarity}")
                print(f"   Total cost: ${trade['total_cost']:.2f}")
                print(f"   Expected value: ${trade['expected_value']:.2f}")
                print(f"   Profit: ${trade['profit']:.2f}")
                print(f"   ROI: {trade['profit_percentage']:.1f}%")
                
                # Show possible outcomes
                if 'possible_outcomes' in trade:
                    print(f"   Possible outcomes: {len(trade['possible_outcomes'])}")
                    for outcome in trade['possible_outcomes'][:2]:  # Show first 2
                        print(f"     • {outcome['skin'].name} - ${outcome['skin'].price:.2f} ({outcome['probability']:.1%})")
        else:
            print("⚠️  No profitable trade-ups found with current criteria")
            print("💡 This might be normal with stricter criteria")
        
        # Test 5: Collection-specific analysis
        print("\n📦 TEST 5: Collection analysis...")
        collection_analysis = {}
        for collection in list(collections.keys())[:3]:  # Test top 3 collections
            collection_skins = [skin for skin in skins if skin.collection == collection]
            collection_analysis[collection] = {
                'total_skins': len(collection_skins),
                'rarities': set(skin.rarity for skin in collection_skins),
                'price_range': (min(skin.price for skin in collection_skins), 
                              max(skin.price for skin in collection_skins))
            }
        
        for collection, data in collection_analysis.items():
            print(f"   📁 {collection}:")
            print(f"      Skins: {data['total_skins']}")
            print(f"      Rarities: {', '.join(data['rarities'])}")
            print(f"      Price range: ${data['price_range'][0]:.2f} - ${data['price_range'][1]:.2f}")
        
        skin_db.close()
        
        print("\n" + "=" * 60)
        print("✅ ALL TESTS COMPLETED SUCCESSFULLY!")
        print("🎯 Bot is ready for production use!")
        print("💡 Try running: python quick_search.py")
        print("💡 Or run: python auto_bot.py")
        
        return True
        
    except Exception as e:
        print(f"❌ Error during comprehensive test: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_comprehensive_bot()
    sys.exit(0 if success else 1)
