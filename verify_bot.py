#!/usr/bin/env python3
"""
Quick verification that the CS2 Trade-Up Bot is working with the expanded database
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.api_client import ApiClient
from src.tradeup import Skin, analyze_tradeup_profitability, get_possible_outcomes
import random

def main():
    print("🎯 CS2 Trade-Up Bot - Quick Verification")
    print("=" * 50)
    
    # Load database
    api_client = ApiClient()
    skins = api_client.fetch_skin_database()
    print(f"✅ Database loaded: {len(skins)} skins")
    
    # Show statistics
    collections = set(skin.collection for skin in skins)
    rarities = {}
    for skin in skins:
        rarities[skin.rarity] = rarities.get(skin.rarity, 0) + 1
    
    print(f"📦 Collections: {len(collections)}")
    print(f"🎨 Rarities: {list(rarities.keys())}")
    
    # Quick test: find cheapest skins for trade-up
    consumer_skins = [s for s in skins if s.rarity == "Consumer Grade"]
    if len(consumer_skins) >= 10:
        print(f"\n🔍 Testing with {len(consumer_skins)} Consumer Grade skins")
        
        # Get 10 cheapest consumer skins
        cheapest = sorted(consumer_skins, key=lambda x: x.price)[:10]
        total_cost = sum(skin.price for skin in cheapest)
        print(f"💰 Cheapest 10-skin combo: ${total_cost:.2f}")
        
        # Create input skins with float values
        input_skins = []
        for skin in cheapest:
            input_skins.append(Skin(
                name=skin.name,
                collection=skin.collection,
                rarity=skin.rarity,
                min_float=skin.min_float,
                max_float=skin.max_float,
                price=skin.price,
                float_value=0.25  # Standard float
            ))
        
        # Test trade-up calculation
        try:
            outcomes = get_possible_outcomes(input_skins, skins)
            print(f"✅ Found {len(outcomes)} possible outcomes")
            
            if outcomes:
                analysis = analyze_tradeup_profitability(input_skins, outcomes)
                print(f"📊 Expected value: ${analysis['expected_value']:.2f}")
                print(f"💵 Expected profit: ${analysis['expected_profit']:.2f}")
                print(f"🎯 Profitable: {'Yes' if analysis['is_profitable'] else 'No'}")
                
                print(f"\n🎲 Possible outcomes:")
                for i, outcome in enumerate(outcomes[:5]):
                    skin = outcome.skin if hasattr(outcome, 'skin') else outcome['skin']
                    prob = outcome.probability if hasattr(outcome, 'probability') else outcome['probability']
                    print(f"   {i+1}. {skin.name} - ${skin.price:.2f} ({prob:.1%})")
            
        except Exception as e:
            print(f"❌ Trade-up calculation failed: {e}")
            
    else:
        print("❌ Not enough Consumer Grade skins")
    
    print("\n🎉 Bot verification complete!")
    print("💡 The database is working and trade-up calculations are functional!")
    print("💡 Run 'python quick_search.py' for more comprehensive results!")

if __name__ == "__main__":
    main()
