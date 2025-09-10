"""
Quick Search - Find profitable trade-ups immediately with preset parameters.

This script performs a fast search with reasonable defaults to quickly find
profitable trade-ups without user configuration.
"""

import os
import sys
from datetime import datetime

# Add project root to path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

from src.auto_finder import AutomaticTradeUpFinder, SearchCriteria, format_search_results
from src.api_client import SkinDatabase


def quick_search():
    """Perform a quick search with optimized parameters."""
    print("CS2 Trade-Up Bot - Quick Search")
    print("=" * 40)
    print("Searching for profitable trade-ups with optimized parameters...")
    print()
    
    try:
        # Initialize database
        skin_db = SkinDatabase()
        all_skins = skin_db.get_all_skins()
        
        if not all_skins:
            print("❌ No skins found in database.")
            print("Please run: python scripts/fetch_skins.py")
            return
        
        print(f"✅ Database loaded: {len(all_skins)} skins")
        
        # Initialize finder
        finder = AutomaticTradeUpFinder(skin_db)
        
        # Define multiple search strategies
        search_strategies = [
            {
                "name": "Conservative (Low Risk)",
                "criteria": SearchCriteria(
                    max_input_cost=20.0,
                    min_profit_percentage=5.0,
                    max_risk_tolerance=0.2,
                    input_rarity="Mil-Spec",
                    max_combinations=2000
                )
            },
            {
                "name": "Moderate (Balanced)",
                "criteria": SearchCriteria(
                    max_input_cost=50.0,
                    min_profit_percentage=10.0,
                    max_risk_tolerance=0.4,
                    input_rarity="Mil-Spec",
                    max_combinations=3000
                )
            },
            {
                "name": "Aggressive (High Profit)",
                "criteria": SearchCriteria(
                    max_input_cost=100.0,
                    min_profit_percentage=20.0,
                    max_risk_tolerance=0.6,
                    input_rarity="Industrial Grade",
                    max_combinations=2000
                )
            }
        ]
        
        all_results = []
        
        for strategy in search_strategies:
            print(f"\n🔍 {strategy['name']} Strategy")
            print("-" * 30)
            
            results = finder.search_profitable_tradeups(strategy['criteria'])
            
            if results:
                print(f"✅ Found {len(results)} profitable trade-ups")
                all_results.extend(results)
                
                # Show top 2 from this strategy
                top_results = results[:2]
                for i, result in enumerate(top_results, 1):
                    print(f"\n  #{i}: {result.profit_percentage:.1f}% profit")
                    print(f"       Cost: ${result.input_cost:.2f}, Profit: ${result.expected_profit:.2f}")
                    print(f"       Risk: {result.risk_score:.1%}, Collections: {len(result.collections_used)}")
            else:
                print("❌ No profitable trade-ups found")
        
        # Summary of all results
        if all_results:
            # Remove duplicates and sort by profit
            unique_results = []
            seen_combinations = set()
            
            for result in all_results:
                # Create a signature for this combination
                skin_names = sorted([skin['name'] for skin in result.input_skins])
                signature = tuple(skin_names)
                
                if signature not in seen_combinations:
                    seen_combinations.add(signature)
                    unique_results.append(result)
            
            unique_results.sort(key=lambda x: x.profit_percentage, reverse=True)
            
            print(f"\n🎉 SUMMARY: {len(unique_results)} unique profitable trade-ups found!")
            print("\nTOP 5 OVERALL:")
            print(format_search_results(unique_results, top_n=5))
            
            # Save results
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"data/quick_search_{timestamp}.json"
            finder.save_results(unique_results, filename)
            
        else:
            print("\n❌ No profitable trade-ups found with any strategy.")
            print("\nTips to find profitable trade-ups:")
            print("1. Market prices change frequently - try again later")
            print("2. Look for skins with high price volatility")
            print("3. Consider lower-tier rarities for smaller but safer profits")
            print("4. Use the manual bot (python main.py) to test specific combinations")
        
        skin_db.close()
        
    except Exception as e:
        print(f"❌ Error during search: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    quick_search()
