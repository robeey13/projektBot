"""
Test the automatic finder functionality.
"""

import os
import sys

# Add project root to path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

from src.auto_finder import AutomaticTradeUpFinder, SearchCriteria
from src.api_client import SkinDatabase


def test_auto_finder():
    """Test the automatic finder."""
    print("Testing Automatic Trade-Up Finder...")
    
    try:
        # Initialize
        skin_db = SkinDatabase("data/skins.db")
        all_skins = skin_db.get_all_skins()
        print(f"Loaded {len(all_skins)} skins")
        
        # Create finder
        finder = AutomaticTradeUpFinder(skin_db)
        
        # Test criteria
        criteria = SearchCriteria(
            max_input_cost=10.0,
            min_profit_percentage=5.0,
            max_risk_tolerance=0.5,
            input_rarity="Mil-Spec",
            max_combinations=100  # Small number for testing
        )
        
        print("Testing with small search space...")
        
        # Filter skins
        filtered_skins = finder.filter_skins_by_criteria(criteria)
        print(f"Filtered to {len(filtered_skins)} skins")
        
        # Generate combinations
        combinations = finder.generate_combinations(filtered_skins, criteria)
        print(f"Generated {len(combinations)} combinations")
        
        if combinations:
            print("Testing evaluation of first combination...")
            result = finder.evaluate_combination(combinations[0], criteria)
            
            if result:
                print(f"✅ Found profitable trade-up!")
                print(f"   Profit: {result.profit_percentage:.1f}%")
                print(f"   Cost: ${result.input_cost:.2f}")
                print(f"   Expected Value: ${result.expected_value:.2f}")
            else:
                print("❌ First combination not profitable")
        
        skin_db.close()
        print("✅ Test completed successfully!")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    test_auto_finder()
