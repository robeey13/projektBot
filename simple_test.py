#!/usr/bin/env python3
"""
Simple script to test the automatic trade-up finder directly
"""

import os
import sys

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.api_client import ApiClient
from src.tradeup import Skin, analyze_tradeup_profitability, get_possible_outcomes
import random

def simple_find_profitable_trades(skins, max_cost=25.0, min_profit_percent=15.0):
    """Simple trade-up finder without multiprocessing."""
    print(f"🔍 Simple search: max cost ${max_cost}, min profit {min_profit_percent}%")
    
    # Group skins by rarity for trade-ups
    rarity_groups = {}
    for skin in skins:
        if skin.rarity not in rarity_groups:
            rarity_groups[skin.rarity] = []
        rarity_groups[skin.rarity].append(skin)
    
    print(f"📊 Available rarities: {list(rarity_groups.keys())}")
    
    profitable_trades = []
    combinations_tested = 0
    
    # Test Consumer Grade -> Industrial Grade trade-ups
    if "Consumer Grade" in rarity_groups and len(rarity_groups["Consumer Grade"]) >= 10:
        consumer_skins = rarity_groups["Consumer Grade"]
        print(f"🎯 Testing Consumer Grade trade-ups with {len(consumer_skins)} skins")
        
        # Test 50 random combinations
        for i in range(50):
            combination = random.sample(consumer_skins, 10)
            total_cost = sum(skin.price for skin in combination)
            
            if total_cost <= max_cost:
                # Add float values
                input_skins = []
                for skin in combination:
                    skin_with_float = Skin(
                        name=skin.name,
                        collection=skin.collection,
                        rarity=skin.rarity,
                        min_float=skin.min_float,
                        max_float=skin.max_float,
                        price=skin.price,
                        float_value=random.uniform(skin.min_float, skin.max_float)
                    )
                    input_skins.append(skin_with_float)
                
                try:
                    # Get possible outcomes
                    outcomes = get_possible_outcomes(input_skins, skins)
                    
                    if outcomes:
                        # Analyze profitability
                        analysis = analyze_tradeup_profitability(input_skins, outcomes)
                        
                        profit_percent = (analysis['expected_profit'] / analysis['input_cost']) * 100
                        
                        if analysis['is_profitable'] and profit_percent >= min_profit_percent:
                            trade_result = {
                                'input_skins': input_skins,
                                'possible_outcomes': outcomes,
                                'total_cost': analysis['input_cost'],
                                'expected_value': analysis['expected_value'],
                                'profit': analysis['expected_profit'],
                                'profit_percentage': profit_percent,
                                'collections': list(set(skin.collection for skin in input_skins))
                            }
                            profitable_trades.append(trade_result)
                            print(f"   💰 Found profitable trade: ${analysis['expected_profit']:.2f} profit ({profit_percent:.1f}% ROI)")
                
                except Exception as e:
                    pass  # Skip failed combinations
                
                combinations_tested += 1
    
    # Test Industrial Grade -> Mil-Spec trade-ups
    if "Industrial Grade" in rarity_groups and len(rarity_groups["Industrial Grade"]) >= 10:
        industrial_skins = rarity_groups["Industrial Grade"]
        print(f"🎯 Testing Industrial Grade trade-ups with {len(industrial_skins)} skins")
        
        # Test 30 random combinations
        for i in range(30):
            combination = random.sample(industrial_skins, 10)
            total_cost = sum(skin.price for skin in combination)
            
            if total_cost <= max_cost:
                # Add float values
                input_skins = []
                for skin in combination:
                    skin_with_float = Skin(
                        name=skin.name,
                        collection=skin.collection,
                        rarity=skin.rarity,
                        min_float=skin.min_float,
                        max_float=skin.max_float,
                        price=skin.price,
                        float_value=random.uniform(skin.min_float, skin.max_float)
                    )
                    input_skins.append(skin_with_float)
                
                try:
                    # Get possible outcomes
                    outcomes = get_possible_outcomes(input_skins, skins)
                    
                    if outcomes:
                        # Analyze profitability
                        analysis = analyze_tradeup_profitability(input_skins, outcomes)
                        
                        profit_percent = (analysis['expected_profit'] / analysis['input_cost']) * 100
                        
                        if analysis['is_profitable'] and profit_percent >= min_profit_percent:
                            trade_result = {
                                'input_skins': input_skins,
                                'possible_outcomes': outcomes,
                                'total_cost': analysis['input_cost'],
                                'expected_value': analysis['expected_value'],
                                'profit': analysis['expected_profit'],
                                'profit_percentage': profit_percent,
                                'collections': list(set(skin.collection for skin in input_skins))
                            }
                            profitable_trades.append(trade_result)
                            print(f"   💰 Found profitable trade: ${analysis['expected_profit']:.2f} profit ({profit_percent:.1f}% ROI)")
                
                except Exception as e:
                    pass  # Skip failed combinations
                
                combinations_tested += 1
    
    print(f"📊 Tested {combinations_tested} combinations")
    profitable_trades.sort(key=lambda x: x['profit_percentage'], reverse=True)
    
    return profitable_trades

def main():
    print("🚀 CS2 Trade-Up Bot - Simple Test")
    print("=" * 50)
    
    try:
        # Load comprehensive skin database
        print("📝 Loading skin database...")
        api_client = ApiClient()
        skins = api_client.fetch_skin_database()
        print(f"✅ Loaded {len(skins)} skins")
        
        # Show distribution
        rarities = {}
        for skin in skins:
            rarities[skin.rarity] = rarities.get(skin.rarity, 0) + 1
        
        print("\n🎨 Rarity distribution:")
        for rarity, count in sorted(rarities.items()):
            print(f"   {rarity}: {count} skins")
        
        # Find profitable trades
        print("\n🔍 Searching for profitable trade-ups...")
        profitable_trades = simple_find_profitable_trades(skins, max_cost=25.0, min_profit_percent=10.0)
        
        if profitable_trades:
            print(f"\n🎉 Found {len(profitable_trades)} profitable trade-ups!")
            
            # Show top 5 results
            for i, trade in enumerate(profitable_trades[:5]):
                print(f"\n🏆 Trade-up #{i+1}:")
                print(f"   📦 Collections: {', '.join(trade['collections'])}")
                print(f"   🎯 Input rarity: {trade['input_skins'][0].rarity}")
                print(f"   💰 Total cost: ${trade['total_cost']:.2f}")
                print(f"   📈 Expected value: ${trade['expected_value']:.2f}")
                print(f"   💵 Profit: ${trade['profit']:.2f}")
                print(f"   📊 ROI: {trade['profit_percentage']:.1f}%")
                
                # Show top 3 possible outcomes
                print(f"   🎲 Top outcomes:")
                for j, outcome in enumerate(trade['possible_outcomes'][:3]):
                    print(f"      {j+1}. {outcome['skin'].name} - ${outcome['skin'].price:.2f} ({outcome['probability']:.1%})")
        else:
            print("⚠️  No profitable trade-ups found")
            print("💡 Try adjusting the search criteria")
        
        print("\n✅ Test completed!")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
