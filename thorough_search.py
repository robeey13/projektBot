#!/usr/bin/env python3
"""
Thorough CS2 Trade-Up Bot - Balanced Analysis

This version balances thoroughness with reasonable runtime:
- 5-10 float variants per skin
- Tests 1000+ combinations systematically
- More realistic profit thresholds
- Should run for 30-60 minutes
"""

import sys
import os
import time
import random
from datetime import datetime

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.api_client import ApiClient
from src.tradeup import Skin, analyze_tradeup_profitability, get_possible_outcomes


class ThoroughTradeUpFinder:
    """Thorough trade-up finder with systematic analysis."""
    
    def __init__(self, skins):
        self.all_skins = skins
        self.combinations_tested = 0
        self.profitable_found = 0
        
        # Organize skins by rarity and collection
        self.skins_by_rarity = {}
        self.skins_by_collection = {}
        
        for skin in skins:
            # By rarity
            if skin.rarity not in self.skins_by_rarity:
                self.skins_by_rarity[skin.rarity] = []
            self.skins_by_rarity[skin.rarity].append(skin)
            
            # By collection
            if skin.collection not in self.skins_by_collection:
                self.skins_by_collection[skin.collection] = []
            self.skins_by_collection[skin.collection].append(skin)
    
    def create_float_variants(self, skin, num_variants=5):
        """Create multiple float variants of a skin."""
        variants = []
        
        if skin.min_float == skin.max_float:
            # Fixed float
            variant = Skin(
                name=skin.name, collection=skin.collection, rarity=skin.rarity,
                min_float=skin.min_float, max_float=skin.max_float, 
                price=skin.price, float_value=skin.min_float
            )
            variants.append(variant)
        else:
            # Generate strategic float values
            float_range = skin.max_float - skin.min_float
            
            for i in range(num_variants):
                if i == 0:
                    # Best possible float
                    float_val = skin.min_float + 0.001
                elif i == num_variants - 1:
                    # Worst possible float  
                    float_val = skin.max_float - 0.001
                else:
                    # Distribute across range with bias toward better floats
                    progress = i / (num_variants - 1)
                    # Square the progress to bias toward lower floats
                    adjusted_progress = progress ** 2
                    float_val = skin.min_float + (float_range * adjusted_progress)
                
                # Ensure within bounds
                float_val = max(skin.min_float, min(skin.max_float, float_val))
                
                variant = Skin(
                    name=skin.name, collection=skin.collection, rarity=skin.rarity,
                    min_float=skin.min_float, max_float=skin.max_float,
                    price=skin.price, float_value=float_val
                )
                variants.append(variant)
        
        return variants
    
    def test_combination_thoroughly(self, base_skins, max_cost, min_profit_percent=0.5):
        """Test a combination with multiple float variants."""
        best_result = None
        variants_tested = 0
        
        # Generate float variants for each skin
        all_variants = []
        for skin in base_skins:
            variants = self.create_float_variants(skin, 5)  # 5 variants per skin
            all_variants.extend(variants)
        
        # Test multiple random combinations of variants
        for test_num in range(20):  # Test 20 different float combinations
            try:
                # Pick one variant of each skin
                combination = []
                for i, base_skin in enumerate(base_skins):
                    skin_variants = [v for v in all_variants if v.name == base_skin.name]
                    chosen_variant = random.choice(skin_variants)
                    combination.append(chosen_variant)
                
                total_cost = sum(skin.price for skin in combination)
                if total_cost > max_cost:
                    continue
                
                # Analyze this combination
                outcomes = get_possible_outcomes(combination, self.all_skins)
                if not outcomes:
                    continue
                
                analysis = analyze_tradeup_profitability(combination, outcomes)
                
                # Calculate profit percentage
                profit_percent = (analysis['expected_profit'] / analysis['input_cost']) * 100
                
                if analysis['is_profitable'] and profit_percent >= min_profit_percent:
                    result = {
                        'input_skins': combination,
                        'outcomes': outcomes,
                        'total_cost': analysis['input_cost'],
                        'expected_value': analysis['expected_value'],
                        'profit': analysis['expected_profit'],
                        'profit_percentage': profit_percent,
                        'analysis': analysis,
                        'float_info': {
                            'avg_float': sum(s.float_value for s in combination) / len(combination),
                            'best_float': min(s.float_value for s in combination),
                            'worst_float': max(s.float_value for s in combination)
                        }
                    }
                    
                    if best_result is None or result['profit_percentage'] > best_result['profit_percentage']:
                        best_result = result
                
                variants_tested += 1
                
            except Exception as e:
                continue
        
        self.combinations_tested += variants_tested
        if best_result:
            self.profitable_found += 1
        
        return best_result
    
    def systematic_search(self, max_cost=25.0, min_profit_percent=0.5, max_runtime_minutes=60):
        """Perform systematic search across all viable combinations."""
        print(f"🎯 SYSTEMATIC TRADE-UP SEARCH")
        print(f"💰 Max cost: ${max_cost}")
        print(f"📈 Min profit: {min_profit_percent}%")
        print(f"⏰ Max runtime: {max_runtime_minutes} minutes")
        print("")
        
        start_time = time.time()
        timeout = max_runtime_minutes * 60
        
        profitable_trades = []
        
        # Test Consumer Grade -> Industrial Grade trades
        if "Consumer Grade" in self.skins_by_rarity:
            consumer_skins = [s for s in self.skins_by_rarity["Consumer Grade"] 
                            if s.price <= max_cost / 8]  # Max 1/8 budget per skin
            
            print(f"🎨 Testing Consumer Grade trades with {len(consumer_skins)} eligible skins")
            
            if len(consumer_skins) >= 10:
                # Test within each collection first
                collection_groups = {}
                for skin in consumer_skins:
                    if skin.collection not in collection_groups:
                        collection_groups[skin.collection] = []
                    collection_groups[skin.collection].append(skin)
                
                for collection, coll_skins in collection_groups.items():
                    if len(coll_skins) >= 10 and time.time() - start_time < timeout:
                        print(f"   📦 Testing {collection} ({len(coll_skins)} skins)")
                        
                        # Test 50 combinations from this collection
                        for test_num in range(50):
                            if time.time() - start_time >= timeout:
                                break
                            
                            combination = random.sample(coll_skins, 10)
                            result = self.test_combination_thoroughly(
                                combination, max_cost, min_profit_percent)
                            
                            if result:
                                profitable_trades.append(result)
                                print(f"      💰 Found profit: {result['profit_percentage']:.2f}% "
                                      f"(${result['profit']:.2f})")
                            
                            if test_num % 10 == 0:
                                elapsed = time.time() - start_time
                                print(f"      📊 {test_num}/50 tests, "
                                      f"{self.combinations_tested} total tested, "
                                      f"{self.profitable_found} profitable, "
                                      f"{elapsed/60:.1f}min elapsed")
                
                # Test mixed collection combinations
                if time.time() - start_time < timeout:
                    print(f"   🔀 Testing mixed Consumer Grade combinations")
                    for test_num in range(100):
                        if time.time() - start_time >= timeout:
                            break
                        
                        combination = random.sample(consumer_skins, 10)
                        # Only test if it uses multiple collections
                        collections_in_combo = set(s.collection for s in combination)
                        if len(collections_in_combo) >= 2:
                            result = self.test_combination_thoroughly(
                                combination, max_cost, min_profit_percent)
                            
                            if result:
                                profitable_trades.append(result)
                                print(f"      💰 Mixed profit: {result['profit_percentage']:.2f}% "
                                      f"(${result['profit']:.2f})")
                        
                        if test_num % 20 == 0:
                            elapsed = time.time() - start_time
                            print(f"      📊 {test_num}/100 mixed tests, "
                                  f"{elapsed/60:.1f}min elapsed")
        
        # Test Industrial Grade -> Mil-Spec trades
        if "Industrial Grade" in self.skins_by_rarity and time.time() - start_time < timeout:
            industrial_skins = [s for s in self.skins_by_rarity["Industrial Grade"] 
                              if s.price <= max_cost / 8]
            
            print(f"\n🎨 Testing Industrial Grade trades with {len(industrial_skins)} eligible skins")
            
            if len(industrial_skins) >= 10:
                # Test within collections
                collection_groups = {}
                for skin in industrial_skins:
                    if skin.collection not in collection_groups:
                        collection_groups[skin.collection] = []
                    collection_groups[skin.collection].append(skin)
                
                for collection, coll_skins in collection_groups.items():
                    if len(coll_skins) >= 10 and time.time() - start_time < timeout:
                        print(f"   📦 Testing {collection} ({len(coll_skins)} skins)")
                        
                        # Test 30 combinations from this collection
                        for test_num in range(30):
                            if time.time() - start_time >= timeout:
                                break
                            
                            combination = random.sample(coll_skins, 10)
                            result = self.test_combination_thoroughly(
                                combination, max_cost, min_profit_percent)
                            
                            if result:
                                profitable_trades.append(result)
                                print(f"      💰 Found profit: {result['profit_percentage']:.2f}% "
                                      f"(${result['profit']:.2f})")
        
        # Test Mil-Spec -> Restricted trades  
        if "Mil-Spec" in self.skins_by_rarity and time.time() - start_time < timeout:
            milspec_skins = [s for s in self.skins_by_rarity["Mil-Spec"] 
                           if s.price <= max_cost / 8]
            
            print(f"\n🎨 Testing Mil-Spec trades with {len(milspec_skins)} eligible skins")
            
            if len(milspec_skins) >= 10:
                # Test within collections
                collection_groups = {}
                for skin in milspec_skins:
                    if skin.collection not in collection_groups:
                        collection_groups[skin.collection] = []
                    collection_groups[skin.collection].append(skin)
                
                for collection, coll_skins in collection_groups.items():
                    if len(coll_skins) >= 10 and time.time() - start_time < timeout:
                        print(f"   📦 Testing {collection} ({len(coll_skins)} skins)")
                        
                        # Test 20 combinations from this collection
                        for test_num in range(20):
                            if time.time() - start_time >= timeout:
                                break
                            
                            combination = random.sample(coll_skins, 10)
                            result = self.test_combination_thoroughly(
                                combination, max_cost, min_profit_percent)
                            
                            if result:
                                profitable_trades.append(result)
                                print(f"      💰 Found profit: {result['profit_percentage']:.2f}% "
                                      f"(${result['profit']:.2f})")
        
        # Sort by profitability
        profitable_trades.sort(key=lambda x: x['profit_percentage'], reverse=True)
        
        elapsed_time = time.time() - start_time
        print(f"\n✅ SYSTEMATIC SEARCH COMPLETE")
        print(f"⏰ Runtime: {elapsed_time/60:.1f} minutes")
        print(f"📊 Combinations tested: {self.combinations_tested:,}")
        print(f"🎯 Profitable trades found: {len(profitable_trades)}")
        print(f"📈 Success rate: {len(profitable_trades)/max(1, self.combinations_tested)*100:.3f}%")
        
        return profitable_trades


def display_results(results):
    """Display the results in detail."""
    if not results:
        print("❌ No profitable trades found")
        return
    
    print(f"\n🎉 FOUND {len(results)} PROFITABLE TRADE-UPS!")
    print("=" * 60)
    
    for i, trade in enumerate(results[:5]):  # Show top 5
        print(f"\n🏆 RANK #{i+1}")
        print(f"   💰 Input Cost: ${trade['total_cost']:.2f}")
        print(f"   📈 Expected Value: ${trade['expected_value']:.2f}")
        print(f"   💵 Expected Profit: ${trade['profit']:.2f}")
        print(f"   📊 Profit Percentage: {trade['profit_percentage']:.2f}%")
        
        # Float information
        float_info = trade['float_info']
        print(f"   📏 Avg Float: {float_info['avg_float']:.3f}")
        print(f"   📏 Float Range: {float_info['best_float']:.3f} - {float_info['worst_float']:.3f}")
        
        # Input skins
        collections = set(skin.collection for skin in trade['input_skins'])
        print(f"   📦 Collections: {', '.join(collections)}")
        print(f"   🎨 Input Rarity: {trade['input_skins'][0].rarity}")
        
        # Top outcomes
        print(f"   🎲 Top 3 Outcomes:")
        for j, outcome in enumerate(trade['outcomes'][:3]):
            skin = outcome.skin if hasattr(outcome, 'skin') else outcome['skin']
            prob = outcome.probability if hasattr(outcome, 'probability') else outcome['probability']
            print(f"      {j+1}. {skin.name} - ${skin.price:.2f} ({prob:.1%})")


def main():
    print("🎯 THOROUGH CS2 TRADE-UP ANALYSIS")
    print("=" * 50)
    print("⏰ This will run for 30-60 minutes")
    print("🔍 Testing multiple float variants per skin")
    print("📊 Systematic analysis across all collections")
    print("💎 Looking for 0.5%+ profit opportunities")
    print("")
    
    # Load database
    api_client = ApiClient()
    skins = api_client.fetch_skin_database()
    print(f"✅ Loaded {len(skins)} skins")
    
    # Initialize finder
    finder = ThoroughTradeUpFinder(skins)
    
    print(f"\n📊 Database breakdown:")
    for rarity, skins_list in finder.skins_by_rarity.items():
        print(f"   {rarity}: {len(skins_list)} skins")
    
    # Start systematic search
    print(f"\n🚀 Starting systematic search...")
    print(f"⏰ Begin time: {datetime.now().strftime('%H:%M:%S')}")
    
    results = finder.systematic_search(
        max_cost=25.0,
        min_profit_percent=0.5,  # Accept even 0.5% profit
        max_runtime_minutes=60
    )
    
    # Display results
    display_results(results)
    
    if results:
        print(f"\n💡 These trades can be scaled up by running multiple times!")
        print(f"🔄 Market prices change - results may vary over time")
    else:
        print(f"\n💡 No profitable trades found, but this is realistic!")
        print(f"📊 The analysis was thorough: {finder.combinations_tested:,} combinations tested")
        print(f"🕐 Try running again when market conditions change")


if __name__ == "__main__":
    main()
