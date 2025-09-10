"""
Main CLI application for CS2 Trade-Up Bot.

This script provides a command-line interface for calculating CS2 trade-up profitability.
"""

import os
import sys
from typing import List, Optional

# Add the project root to Python path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

from src.tradeup import Skin, analyze_tradeup_profitability, get_possible_outcomes
from src.api_client import ApiClient, SkinDatabase


def print_banner():
    """Print the application banner."""
    print("=" * 60)
    print("               CS2 TRADE-UP BOT")
    print("=" * 60)
    print("Calculate profitable CS2 trade-ups with real-time data")
    print("=" * 60)
    print()


def print_skin_info(skin: Skin, float_value: float = None):
    """Print formatted skin information."""
    float_str = f" (Float: {float_value:.4f})" if float_value else ""
    print(f"  {skin.name}{float_str}")
    print(f"    Collection: {skin.collection}")
    print(f"    Rarity: {skin.rarity}")
    print(f"    Price: ${skin.price:.2f}")
    print(f"    Float Range: {skin.min_float:.3f} - {skin.max_float:.3f}")


def get_user_input_skins(skin_db: SkinDatabase) -> List[Skin]:
    """
    Get 10 input skins from user input.
    
    Args:
        skin_db: Skin database instance
        
    Returns:
        List of 10 input skins with float values
    """
    print("Enter 10 skins for your trade-up:")
    print("Format: skin_name float_value")
    print("Example: AK-47 | Redline 0.15")
    print("Type 'list' to see available skins, 'help' for commands\n")
    
    input_skins = []
    all_skins = skin_db.get_all_skins()
    
    while len(input_skins) < 10:
        try:
            user_input = input(f"Skin {len(input_skins) + 1}/10: ").strip()
            
            if user_input.lower() == 'help':
                print("\nCommands:")
                print("  list - Show all available skins")
                print("  list [collection] - Show skins from specific collection")
                print("  quit - Exit the program")
                print("  clear - Clear current inputs and start over")
                continue
            
            if user_input.lower() == 'quit':
                sys.exit(0)
            
            if user_input.lower() == 'clear':
                input_skins = []
                print("Inputs cleared. Starting over...\n")
                continue
            
            if user_input.lower().startswith('list'):
                parts = user_input.split(' ', 1)
                if len(parts) > 1:
                    collection = parts[1]
                    filtered_skins = [s for s in all_skins if collection.lower() in s.collection.lower()]
                else:
                    filtered_skins = all_skins
                
                print(f"\nAvailable skins ({len(filtered_skins)}):")
                for skin in filtered_skins[:20]:  # Limit to first 20
                    print(f"  {skin.name} - {skin.collection} ({skin.rarity}) - ${skin.price:.2f}")
                if len(filtered_skins) > 20:
                    print(f"  ... and {len(filtered_skins) - 20} more")
                print()
                continue
            
            # Parse skin name and float
            parts = user_input.rsplit(' ', 1)
            if len(parts) != 2:
                print("Invalid format. Use: skin_name float_value")
                continue
            
            skin_name, float_str = parts
            try:
                float_value = float(float_str)
                if not 0.0 <= float_value <= 1.0:
                    print("Float value must be between 0.0 and 1.0")
                    continue
            except ValueError:
                print("Invalid float value")
                continue
            
            # Find the skin
            skin = skin_db.find_skin(skin_name)
            if not skin:
                print(f"Skin '{skin_name}' not found. Type 'list' to see available skins.")
                continue
            
            # Check if float is in valid range for this skin
            if not skin.min_float <= float_value <= skin.max_float:
                print(f"Float {float_value:.3f} is outside valid range for {skin.name}")
                print(f"Valid range: {skin.min_float:.3f} - {skin.max_float:.3f}")
                continue
            
            # Create a copy with the float value
            skin_copy = Skin(
                name=skin.name,
                collection=skin.collection,
                rarity=skin.rarity,
                min_float=skin.min_float,
                max_float=skin.max_float,
                price=skin.price,
                float_value=float_value
            )
            
            input_skins.append(skin_copy)
            print(f"Added: {skin.name} (Float: {float_value:.4f})")
            
        except KeyboardInterrupt:
            print("\nExiting...")
            sys.exit(0)
        except Exception as e:
            print(f"Error: {e}")
    
    return input_skins


def display_tradeup_analysis(analysis: dict, input_skins: List[Skin]):
    """Display the complete trade-up analysis."""
    print("\n" + "=" * 60)
    print("                 TRADE-UP ANALYSIS")
    print("=" * 60)
    
    # Input summary
    print("\nINPUT SKINS:")
    total_cost = 0
    for i, skin in enumerate(input_skins, 1):
        print(f"{i:2d}. {skin.name} (Float: {skin.float_value:.4f}) - ${skin.price:.2f}")
        total_cost += skin.price
    
    print(f"\nTotal Input Cost: ${total_cost:.2f}")
    
    # Possible outcomes
    print(f"\nPOSSIBLE OUTCOMES ({analysis['num_outcomes']}):")
    for i, outcome in enumerate(analysis['outcomes'], 1):
        print(f"{i:2d}. {outcome.skin.name}")
        print(f"    Probability: {outcome.probability*100:.1f}%")
        print(f"    Output Float: {outcome.output_float:.4f}")
        print(f"    Market Price: ${outcome.skin.price:.2f}")
        print(f"    After Steam Fee: ${outcome.skin.price * 0.87:.2f}")
    
    # Expected Value Analysis
    print(f"\nEXPECTED VALUE ANALYSIS:")
    print(f"Expected Value (after fees): ${analysis['expected_value']:.2f}")
    print(f"Expected Profit/Loss: ${analysis['expected_profit']:.2f}")
    print(f"Profit Percentage: {analysis['profit_percentage']:.1f}%")
    
    # Best and worst case
    best_case = analysis['best_case']
    worst_case = analysis['worst_case']
    
    print(f"\nBEST CASE: {best_case.skin.name}")
    print(f"  Probability: {best_case.probability*100:.1f}%")
    print(f"  Value: ${best_case.skin.price:.2f}")
    print(f"  Profit: ${best_case.skin.price * 0.87 - total_cost:.2f}")
    
    print(f"\nWORST CASE: {worst_case.skin.name}")
    print(f"  Probability: {worst_case.probability*100:.1f}%")
    print(f"  Value: ${worst_case.skin.price:.2f}")
    print(f"  Loss: ${worst_case.skin.price * 0.87 - total_cost:.2f}")
    
    # Recommendation
    print(f"\nRECOMMENDATION:")
    if analysis['is_profitable']:
        print("✅ PROFITABLE TRADE-UP!")
        print(f"Expected profit of ${analysis['expected_profit']:.2f} ({analysis['profit_percentage']:.1f}%)")
    else:
        print("❌ NOT PROFITABLE")
        print(f"Expected loss of ${abs(analysis['expected_profit']):.2f} ({abs(analysis['profit_percentage']):.1f}%)")
    
    print("=" * 60)


def main():
    """Main application entry point."""
    print_banner()
    
    # Initialize database and API client
    try:
        api_client = ApiClient()
        skin_db = SkinDatabase()
        
        # Check if database exists, if not create it
        if not os.path.exists("data/skins.db"):
            print("Initializing skin database...")
            os.makedirs("data", exist_ok=True)
            skin_db.update_database(api_client)
            print("Database initialized!\n")
        
        # Check if database is empty
        all_skins = skin_db.get_all_skins()
        if not all_skins:
            print("Database is empty. Updating...")
            skin_db.update_database(api_client)
            all_skins = skin_db.get_all_skins()
        
        print(f"Loaded {len(all_skins)} skins from database\n")
        
        while True:
            try:
                # Get user input
                input_skins = get_user_input_skins(skin_db)
                
                # Validate all skins are same rarity
                rarities = set(skin.rarity for skin in input_skins)
                if len(rarities) != 1:
                    print("Error: All input skins must be the same rarity!")
                    continue
                
                # Calculate possible outcomes
                print("\nCalculating trade-up outcomes...")
                possible_outcomes = get_possible_outcomes(input_skins, all_skins)
                
                if not possible_outcomes:
                    print("No possible outcomes found for this trade-up!")
                    continue
                
                # Analyze profitability
                analysis = analyze_tradeup_profitability(input_skins, possible_outcomes)
                
                # Display results
                display_tradeup_analysis(analysis, input_skins)
                
                # Ask if user wants to continue
                while True:
                    choice = input("\nWould you like to analyze another trade-up? (y/n): ").strip().lower()
                    if choice in ['y', 'yes']:
                        print("\n" + "=" * 60 + "\n")
                        break
                    elif choice in ['n', 'no']:
                        print("Thank you for using CS2 Trade-Up Bot!")
                        skin_db.close()
                        sys.exit(0)
                    else:
                        print("Please enter 'y' or 'n'")
                
            except KeyboardInterrupt:
                print("\nExiting...")
                break
            except Exception as e:
                print(f"Error: {e}")
                print("Please try again.")
    
    except Exception as e:
        print(f"Initialization error: {e}")
        sys.exit(1)
    
    finally:
        try:
            skin_db.close()
        except:
            pass


if __name__ == "__main__":
    main()
