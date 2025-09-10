"""
Automatic CS2 Trade-Up Bot - Continuously searches for profitable trade-ups.

This script runs the automatic trade-up finder to continuously search for
profitable combinations and display the results.
"""

import os
import sys
import time
import signal
from datetime import datetime

# Add project root to path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

from src.auto_finder import AutomaticTradeUpFinder, SearchCriteria, format_search_results
from src.api_client import SkinDatabase


class AutomaticBot:
    """Automatic CS2 Trade-Up Bot."""
    
    def __init__(self):
        """Initialize the automatic bot."""
        self.running = True
        self.skin_db = None
        self.finder = None
        
        # Setup signal handlers for graceful shutdown
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)
    
    def _signal_handler(self, signum, frame):
        """Handle shutdown signals."""
        print("\n\nShutting down gracefully...")
        self.running = False
        if self.skin_db:
            self.skin_db.close()
    
    def print_banner(self):
        """Print the bot banner."""
        print("=" * 70)
        print("           CS2 AUTOMATIC TRADE-UP BOT")
        print("=" * 70)
        print("Continuously searching for profitable trade-ups...")
        print("Press Ctrl+C to stop")
        print("=" * 70)
        print()
    
    def get_search_criteria(self) -> SearchCriteria:
        """Get search criteria from user or use defaults."""
        print("Configure Search Parameters:")
        print("(Press Enter to use default values)")
        print()
        
        try:
            # Max input cost
            max_cost_input = input(f"Maximum input cost [default: $50.00]: ").strip()
            max_cost = float(max_cost_input) if max_cost_input else 50.0
            
            # Minimum profit percentage
            min_profit_input = input(f"Minimum profit percentage [default: 10.0%]: ").strip()
            min_profit_pct = float(min_profit_input) if min_profit_input else 10.0
            
            # Risk tolerance
            risk_input = input(f"Risk tolerance (0.0-1.0) [default: 0.3]: ").strip()
            risk_tolerance = float(risk_input) if risk_input else 0.3
            
            # Input rarity
            print("\nAvailable rarities: Consumer Grade, Industrial Grade, Mil-Spec, Restricted, Classified")
            rarity_input = input(f"Input rarity [default: Mil-Spec]: ").strip()
            rarity = rarity_input if rarity_input else "Mil-Spec"
            
            # Collections (optional)
            collections_input = input(f"Specific collections (comma-separated) [default: all]: ").strip()
            collections = [c.strip() for c in collections_input.split(",")] if collections_input else None
            
            return SearchCriteria(
                max_input_cost=max_cost,
                min_profit_percentage=min_profit_pct,
                min_profit_amount=max_cost * (min_profit_pct / 100),  # Dynamic minimum profit
                max_risk_tolerance=risk_tolerance,
                collections=collections,
                input_rarity=rarity,
                max_combinations=5000,  # Reasonable limit for automatic search
                min_skin_price=0.1,
                max_skin_price=max_cost
            )
            
        except ValueError:
            print("Invalid input, using default criteria.")
            return SearchCriteria()
        except KeyboardInterrupt:
            print("\nUsing default criteria.")
            return SearchCriteria()
    
    def display_search_summary(self, criteria: SearchCriteria):
        """Display search criteria summary."""
        print("\nSearch Configuration:")
        print("-" * 30)
        print(f"Input Rarity: {criteria.input_rarity}")
        print(f"Max Input Cost: ${criteria.max_input_cost:.2f}")
        print(f"Min Profit: {criteria.min_profit_percentage:.1f}% (${criteria.min_profit_amount:.2f})")
        print(f"Risk Tolerance: {criteria.max_risk_tolerance:.1%}")
        if criteria.collections:
            print(f"Collections: {', '.join(criteria.collections)}")
        else:
            print("Collections: All available")
        print(f"Max Combinations: {criteria.max_combinations:,}")
        print()
    
    def run_single_search(self, criteria: SearchCriteria):
        """Run a single search iteration."""
        print(f"\n[{datetime.now().strftime('%H:%M:%S')}] Starting search...")
        
        try:
            # Perform search
            results = self.finder.search_profitable_tradeups(criteria)
            
            if results:
                print(f"\n🎉 Found {len(results)} profitable trade-ups!")
                
                # Display top results
                formatted_results = format_search_results(results, top_n=5)
                print(formatted_results)
                
                # Save results
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"data/search_results_{timestamp}.json"
                self.finder.save_results(results, filename)
                
                # Show the most profitable one
                best_result = results[0]
                print(f"\n🏆 BEST TRADE-UP: {best_result.profit_percentage:.1f}% profit")
                print(f"   Input Cost: ${best_result.input_cost:.2f}")
                print(f"   Expected Profit: ${best_result.expected_profit:.2f}")
                print(f"   Risk: {best_result.risk_score:.1%}")
                
            else:
                print("❌ No profitable trade-ups found with current criteria.")
                print("Try adjusting your search parameters (lower profit requirement, higher risk tolerance, etc.)")
                
        except Exception as e:
            print(f"❌ Search failed: {e}")
    
    def run_continuous_mode(self, criteria: SearchCriteria, interval_minutes: int = 30):
        """Run continuous search mode."""
        print(f"\n🔄 Starting continuous mode (searching every {interval_minutes} minutes)")
        print("Press Ctrl+C to stop\n")
        
        search_count = 0
        
        while self.running:
            search_count += 1
            print(f"\n{'='*50}")
            print(f"SEARCH #{search_count} - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"{'='*50}")
            
            self.run_single_search(criteria)
            
            if self.running:
                print(f"\n⏱️  Waiting {interval_minutes} minutes until next search...")
                
                # Wait with periodic status updates
                for i in range(interval_minutes * 60):
                    if not self.running:
                        break
                    time.sleep(1)
                    
                    # Show countdown every minute
                    if i % 60 == 0 and i > 0:
                        remaining_minutes = interval_minutes - (i // 60)
                        print(f"   {remaining_minutes} minutes remaining...")
    
    def run(self):
        """Main bot execution."""
        try:
            self.print_banner()
            
            # Initialize database
            print("Initializing database...")
            self.skin_db = SkinDatabase()
            all_skins = self.skin_db.get_all_skins()
            
            if not all_skins:
                print("❌ No skins found in database. Please run 'python scripts/fetch_skins.py' first.")
                return
            
            print(f"✅ Loaded {len(all_skins)} skins from database\n")
            
            # Initialize finder
            self.finder = AutomaticTradeUpFinder(self.skin_db)
            
            # Get search criteria
            criteria = self.get_search_criteria()
            self.display_search_summary(criteria)
            
            # Ask for mode
            print("Choose mode:")
            print("1. Single search")
            print("2. Continuous search")
            
            try:
                mode_choice = input("Enter choice (1 or 2) [default: 1]: ").strip()
                mode = int(mode_choice) if mode_choice else 1
            except (ValueError, KeyboardInterrupt):
                mode = 1
            
            if mode == 2:
                try:
                    interval_input = input("Search interval in minutes [default: 30]: ").strip()
                    interval = int(interval_input) if interval_input else 30
                except (ValueError, KeyboardInterrupt):
                    interval = 30
                
                self.run_continuous_mode(criteria, interval)
            else:
                self.run_single_search(criteria)
            
        except KeyboardInterrupt:
            pass
        except Exception as e:
            print(f"❌ Bot error: {e}")
        finally:
            if self.skin_db:
                self.skin_db.close()
            print("\n👋 Automatic bot stopped.")


def main():
    """Main entry point."""
    # Ensure data directory exists
    os.makedirs("data", exist_ok=True)
    
    # Run the bot
    bot = AutomaticBot()
    bot.run()


if __name__ == "__main__":
    main()
