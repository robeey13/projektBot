"""
Simple test script to verify the CS2 Trade-Up Bot functionality.
"""

import sys
import os

# Add project root to path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

from src.tradeup import Skin, analyze_tradeup_profitability, get_possible_outcomes
from src.api_client import ApiClient, SkinDatabase


def test_basic_functionality():
    """Test basic bot functionality."""
    print("Testing CS2 Trade-Up Bot...")
    
    # Initialize database
    skin_db = SkinDatabase("data/skins.db")
    all_skins = skin_db.get_all_skins()
    
    print(f"✅ Loaded {len(all_skins)} skins from database")
    
    # Create test input skins (10 Mil-Spec skins)
    mil_spec_skins = [skin for skin in all_skins if skin.rarity == "Mil-Spec"]
    
    if len(mil_spec_skins) < 3:
        print("❌ Not enough Mil-Spec skins for testing")
        return False
    
    # Create 10 input skins with random floats
    input_skins = []
    for i in range(10):
        skin = mil_spec_skins[i % len(mil_spec_skins)]
        test_skin = Skin(
            name=skin.name,
            collection=skin.collection,
            rarity=skin.rarity,
            min_float=skin.min_float,
            max_float=skin.max_float,
            price=skin.price,
            float_value=0.15 + (i * 0.05)  # Float values from 0.15 to 0.65
        )
        input_skins.append(test_skin)
    
    print(f"✅ Created {len(input_skins)} test input skins")
    
    # Calculate possible outcomes
    try:
        outcomes = get_possible_outcomes(input_skins, all_skins)
        print(f"✅ Found {len(outcomes)} possible outcomes")
    except Exception as e:
        print(f"❌ Error calculating outcomes: {e}")
        return False
    
    # Analyze profitability
    try:
        analysis = analyze_tradeup_profitability(input_skins, outcomes)
        print(f"✅ Trade-up analysis completed")
        
        # Print summary
        print(f"\nTrade-up Summary:")
        print(f"Input Cost: ${analysis['input_cost']:.2f}")
        print(f"Expected Value: ${analysis['expected_value']:.2f}")
        print(f"Expected Profit: ${analysis['expected_profit']:.2f}")
        print(f"Profitable: {'Yes' if analysis['is_profitable'] else 'No'}")
        
    except Exception as e:
        print(f"❌ Error analyzing profitability: {e}")
        return False
    
    skin_db.close()
    print("\n🎉 All tests passed!")
    return True


if __name__ == "__main__":
    success = test_basic_functionality()
    sys.exit(0 if success else 1)
