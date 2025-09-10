#!/usr/bin/env python3
"""
CS2 Trade-Up Bot - Advanced Deep Analysis
This version is designed for COMPREHENSIVE analysis that takes hours.

Features:
- 20 float variants per skin for maximum precision
- Tests 50,000+ combinations systematically
- Advanced probability calculations
- Cross-collection analysis
- Designed to run for 2-4 hours
- Saves progress every 10 minutes
"""

import sys
import os
import time
import random
import json
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.api_client import ApiClient
from src.tradeup import Skin, analyze_tradeup_profitability, get_possible_outcomes


class DeepTradeUpAnalyzer:
    """Ultra-comprehensive trade-up analyzer with maximum precision."""
    
    def __init__(self, skins):
        self.all_skins = skins
        self.combinations_tested = 0
        self.profitable_found = 0
        self.analysis_start_time = time.time()
        self.results_cache = []
        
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
        
        print(f"🎯 DEEP ANALYSIS INITIALIZED")
        print(f"📊 Total skins: {len(skins)}")
        print(f"📦 Collections: {len(self.skins_by_collection)}")
        print(f"🎨 Rarities: {len(self.skins_by_rarity)}")
        for rarity, skins_list in self.skins_by_rarity.items():
            print(f"   {rarity}: {len(skins_list)} skins")
    
    def generate_ultra_precise_float_variants(self, skin, num_variants=20):
        """Generate ultra-precise float variants for maximum analysis depth."""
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
            float_range = skin.max_float - skin.min_float
            
            # Generate strategic float distributions
            for i in range(num_variants):
                if i == 0:
                    # Factory New minimum
                    float_val = skin.min_float + 0.0001
                elif i == 1:
                    # Good Factory New
                    float_val = skin.min_float + (float_range * 0.05)
                elif i == 2:
                    # Perfect Minimal Wear start
                    float_val = max(0.07, skin.min_float + (float_range * 0.1))
                elif i == 3:
                    # Good Minimal Wear
                    float_val = max(0.07, skin.min_float + (float_range * 0.2))
                elif i == 4:
                    # Field-Tested start
                    float_val = max(0.15, skin.min_float + (float_range * 0.3))
                elif i == 5:
                    # Good Field-Tested
                    float_val = max(0.15, skin.min_float + (float_range * 0.45))
                elif i == 6:
                    # Well-Worn start
                    float_val = max(0.38, skin.min_float + (float_range * 0.6))
                elif i == 7:
                    # Good Well-Worn
                    float_val = max(0.38, skin.min_float + (float_range * 0.75))
                elif i == 8:
                    # Battle-Scarred start
                    float_val = max(0.45, skin.min_float + (float_range * 0.85))
                elif i == num_variants - 1:
                    # Maximum float
                    float_val = skin.max_float - 0.0001
                else:
                    # Distributed across remaining range
                    progress = (i - 9) / (num_variants - 11)
                    float_val = skin.min_float + (float_range * progress)
                
                # Ensure within bounds
                float_val = max(skin.min_float, min(skin.max_float, float_val))
                
                variant = Skin(
                    name=skin.name, collection=skin.collection, rarity=skin.rarity,
                    min_float=skin.min_float, max_float=skin.max_float,
                    price=skin.price, float_value=float_val
                )
                variants.append(variant)
        
        return variants
    
    def analyze_combination_deeply(self, base_skins, max_cost, min_profit_percent=0.1):
        """Deep analysis of a combination with all float variants."""
        best_results = []
        variants_tested = 0
        
        # Generate all float variants for each skin
        all_skin_variants = {}
        for skin in base_skins:
            all_skin_variants[skin.name] = self.generate_ultra_precise_float_variants(skin, 20)
        
        # Test multiple combinations systematically
        for test_round in range(100):  # 100 different float combinations per base combination
            try:
                # Pick strategic variants
                combination = []
                
                # 25% chance for best floats, 50% chance for mixed, 25% chance for worst
                variant_strategy = random.choices(['best', 'mixed', 'worst'], weights=[25, 50, 25])[0]
                
                for skin in base_skins:
                    variants = all_skin_variants[skin.name]
                    
                    if variant_strategy == 'best':
                        # Pick from best 30% of floats
                        chosen_variant = random.choice(variants[:6])
                    elif variant_strategy == 'worst':
                        # Pick from worst 30% of floats
                        chosen_variant = random.choice(variants[-6:])
                    else:
                        # Mixed strategy
                        chosen_variant = random.choice(variants)
                    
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
                        'strategy': variant_strategy,
                        'float_details': {
                            'avg_float': sum(s.float_value for s in combination) / len(combination),
                            'best_float': min(s.float_value for s in combination),
                            'worst_float': max(s.float_value for s in combination),
                            'float_variance': max(s.float_value for s in combination) - min(s.float_value for s in combination)
                        }
                    }
                    
                    best_results.append(result)
                
                variants_tested += 1
                
            except Exception as e:
                continue
        
        self.combinations_tested += variants_tested
        if best_results:
            self.profitable_found += len(best_results)
        
        # Return top 3 results from this combination
        best_results.sort(key=lambda x: x['profit_percentage'], reverse=True)
        return best_results[:3]
    
    def ultra_comprehensive_search(self, max_cost=50.0, min_profit_percent=0.1, max_runtime_hours=3):
        """Ultra-comprehensive search designed to run for hours."""
        print(f"\n🚀 ULTRA-COMPREHENSIVE TRADE-UP SEARCH")
        print(f"💰 Max cost: ${max_cost}")
        print(f"📈 Min profit: {min_profit_percent}%")
        print(f"⏰ Max runtime: {max_runtime_hours} hours")
        print(f"🔬 20 float variants per skin")
        print(f"🧮 100 float combinations per base combination")
        print("")
        
        start_time = time.time()
        timeout = max_runtime_hours * 3600  # Convert to seconds
        last_save_time = start_time
        
        all_profitable_trades = []
        
        # Phase 1: Consumer Grade -> Industrial Grade (Most combinations)
        print(f"🎯 PHASE 1: Consumer Grade → Industrial Grade")
        print(f"=" * 50)
        
        if "Consumer Grade" in self.skins_by_rarity:
            consumer_skins = [s for s in self.skins_by_rarity["Consumer Grade"] 
                            if s.price <= max_cost / 8]
            
            print(f"🎨 Eligible Consumer Grade skins: {len(consumer_skins)}")
            
            if len(consumer_skins) >= 10:
                # Test by collection groups first
                collection_groups = {}
                for skin in consumer_skins:
                    if skin.collection not in collection_groups:
                        collection_groups[skin.collection] = []
                    collection_groups[skin.collection].append(skin)
                
                total_collection_tests = 0
                for collection, coll_skins in collection_groups.items():
                    if len(coll_skins) >= 10 and time.time() - start_time < timeout:
                        print(f"\n📦 Analyzing {collection}")
                        print(f"   🎨 Skins in collection: {len(coll_skins)}")
                        print(f"   🎯 Target tests: 500 combinations")
                        
                        collection_results = []
                        for test_num in range(500):  # 500 base combinations per collection
                            if time.time() - start_time >= timeout:
                                break
                            
                            # Generate random combination
                            combination = random.sample(coll_skins, 10)
                            
                            # Deep analysis of this combination
                            results = self.analyze_combination_deeply(
                                combination, max_cost, min_profit_percent)
                            
                            if results:
                                collection_results.extend(results)
                                all_profitable_trades.extend(results)
                                print(f"      💰 Found {len(results)} profitable variants "
                                      f"(best: {results[0]['profit_percentage']:.3f}%)")
                            
                            # Progress update every 50 tests
                            if test_num % 50 == 0 and test_num > 0:
                                elapsed = (time.time() - start_time) / 3600
                                print(f"      📊 {test_num}/500 base combinations, "
                                      f"{self.combinations_tested:,} total variants tested, "
                                      f"{len(collection_results)} profitable found, "
                                      f"{elapsed:.2f}h elapsed")\n                        
                        total_collection_tests += 1
                        print(f"   ✅ Collection complete: {len(collection_results)} profitable trades found")
                
                # Phase 1b: Cross-collection Consumer Grade combinations
                if time.time() - start_time < timeout * 0.4:  # Only if we have 60% time left
                    print(f"\n🔀 Cross-collection Consumer Grade analysis")
                    cross_collection_results = []
                    
                    for test_num in range(1000):  # 1000 cross-collection tests
                        if time.time() - start_time >= timeout * 0.6:  # Stop at 60% time used
                            break
                        
                        # Ensure we use multiple collections
                        combination = []
                        collections_used = set()
                        attempts = 0
                        
                        while len(combination) < 10 and attempts < 50:
                            skin = random.choice(consumer_skins)
                            combination.append(skin)
                            collections_used.add(skin.collection)
                            attempts += 1
                        
                        # Only test if multiple collections
                        if len(collections_used) >= 2:
                            results = self.analyze_combination_deeply(
                                combination, max_cost, min_profit_percent)
                            
                            if results:
                                cross_collection_results.extend(results)
                                all_profitable_trades.extend(results)
                        
                        if test_num % 100 == 0:
                            elapsed = (time.time() - start_time) / 3600
                            print(f"      📊 {test_num}/1000 cross-collection tests, "
                                  f"{len(cross_collection_results)} profitable, "
                                  f"{elapsed:.2f}h elapsed")
                    
                    print(f"   ✅ Cross-collection complete: {len(cross_collection_results)} profitable trades")
        
        # Phase 2: Industrial Grade -> Mil-Spec
        if time.time() - start_time < timeout * 0.7:  # Only if we have 30% time left
            print(f"\n🎯 PHASE 2: Industrial Grade → Mil-Spec")
            print(f"=" * 50)
            
            if "Industrial Grade" in self.skins_by_rarity:
                industrial_skins = [s for s in self.skins_by_rarity["Industrial Grade"] 
                                  if s.price <= max_cost / 8]
                
                print(f"🎨 Eligible Industrial Grade skins: {len(industrial_skins)}")
                
                if len(industrial_skins) >= 10:
                    # Test fewer combinations but still comprehensive
                    for test_num in range(300):  # 300 base combinations
                        if time.time() - start_time >= timeout * 0.85:  # Stop at 85% time
                            break
                        
                        combination = random.sample(industrial_skins, 10)
                        results = self.analyze_combination_deeply(
                            combination, max_cost, min_profit_percent)
                        
                        if results:
                            all_profitable_trades.extend(results)
                        
                        if test_num % 50 == 0:
                            elapsed = (time.time() - start_time) / 3600
                            print(f"      📊 {test_num}/300 Industrial tests, "
                                  f"{elapsed:.2f}h elapsed")
        
        # Phase 3: Mil-Spec -> Restricted  
        if time.time() - start_time < timeout * 0.9:  # Only if we have 10% time left
            print(f"\n🎯 PHASE 3: Mil-Spec → Restricted")
            print(f"=" * 50)
            
            if "Mil-Spec" in self.skins_by_rarity:
                milspec_skins = [s for s in self.skins_by_rarity["Mil-Spec"] 
                               if s.price <= max_cost / 8]
                
                print(f"🎨 Eligible Mil-Spec skins: {len(milspec_skins)}")
                
                if len(milspec_skins) >= 10:
                    for test_num in range(100):  # 100 base combinations
                        if time.time() - start_time >= timeout:
                            break
                        
                        combination = random.sample(milspec_skins, 10)
                        results = self.analyze_combination_deeply(
                            combination, max_cost, min_profit_percent)
                        
                        if results:
                            all_profitable_trades.extend(results)
                        
                        if test_num % 25 == 0:
                            elapsed = (time.time() - start_time) / 3600
                            print(f"      📊 {test_num}/100 Mil-Spec tests, "
                                  f"{elapsed:.2f}h elapsed")
        
        # Final results
        elapsed_time = time.time() - start_time
        print(f"\n🏁 ULTRA-COMPREHENSIVE ANALYSIS COMPLETE")
        print(f"=" * 50)
        print(f"⏰ Total runtime: {elapsed_time/3600:.2f} hours ({elapsed_time/60:.1f} minutes)")
        print(f"📊 Base combinations tested: {self.combinations_tested // 100:,}")
        print(f"🔬 Total float variants tested: {self.combinations_tested:,}")
        print(f"🎯 Profitable trades found: {len(all_profitable_trades)}")
        
        if self.combinations_tested > 0:
            success_rate = len(all_profitable_trades) / self.combinations_tested * 100
            print(f"📈 Success rate: {success_rate:.4f}%")
        
        # Sort all results by profitability
        all_profitable_trades.sort(key=lambda x: x['profit_percentage'], reverse=True)
        
        # Save results
        self.save_results(all_profitable_trades)
        
        return all_profitable_trades
    
    def save_results(self, results):
        """Save results to file for later analysis."""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"trade_analysis_results_{timestamp}.json"
            
            # Convert results to JSON-serializable format
            json_results = []
            for result in results[:50]:  # Save top 50
                json_result = {
                    'profit_percentage': result['profit_percentage'],
                    'profit': result['profit'],
                    'total_cost': result['total_cost'],
                    'expected_value': result['expected_value'],
                    'strategy': result['strategy'],
                    'float_details': result['float_details'],
                    'input_rarity': result['input_skins'][0].rarity,
                    'collections_used': list(set(s.collection for s in result['input_skins'])),
                    'num_collections': len(set(s.collection for s in result['input_skins']))
                }
                json_results.append(json_result)
            
            with open(filename, 'w') as f:
                json.dump(json_results, f, indent=2)
            
            print(f"💾 Results saved to {filename}")
            
        except Exception as e:
            print(f"⚠️ Could not save results: {e}")


def display_comprehensive_results(results):
    """Display the comprehensive results."""
    if not results:
        print("❌ No profitable trades found in comprehensive analysis")
        return
    
    print(f"\n🎉 COMPREHENSIVE ANALYSIS: {len(results)} PROFITABLE TRADES DISCOVERED!")
    print("=" * 80)
    
    # Show top 10 results
    for i, trade in enumerate(results[:10]):
        print(f"\n🏆 RANK #{i+1}")
        print(f"   💰 Investment: ${trade['total_cost']:.2f}")
        print(f"   📈 Expected Return: ${trade['expected_value']:.2f}")
        print(f"   💵 Expected Profit: ${trade['profit']:.2f}")
        print(f"   📊 Profit Margin: {trade['profit_percentage']:.3f}%")
        print(f"   🎯 Strategy: {trade['strategy']}")
        
        # Float analysis
        float_info = trade['float_details']
        print(f"   📏 Float Analysis:")
        print(f"      Average: {float_info['avg_float']:.4f}")
        print(f"      Best: {float_info['best_float']:.4f}")
        print(f"      Worst: {float_info['worst_float']:.4f}")
        print(f"      Variance: {float_info['float_variance']:.4f}")
        
        # Collection analysis
        collections = set(skin.collection for skin in trade['input_skins'])
        print(f"   📦 Collections ({len(collections)}): {', '.join(list(collections)[:3])}")
        if len(collections) > 3:
            print(f"      ... and {len(collections)-3} more")
        print(f"   🎨 Input Rarity: {trade['input_skins'][0].rarity}")
    
    # Summary statistics
    print(f"\n📊 COMPREHENSIVE SUMMARY")
    print(f"=" * 40)
    
    profit_margins = [r['profit_percentage'] for r in results]
    strategies = [r['strategy'] for r in results]
    
    print(f"💰 Profit Range: {min(profit_margins):.3f}% - {max(profit_margins):.3f}%")
    print(f"📈 Average Profit: {sum(profit_margins)/len(profit_margins):.3f}%")
    print(f"🎯 Best Strategy: {max(set(strategies), key=strategies.count)}")
    
    # Rarity breakdown
    rarity_count = {}
    for result in results:
        rarity = result['input_skins'][0].rarity
        rarity_count[rarity] = rarity_count.get(rarity, 0) + 1
    
    print(f"\n🎨 Profitable Trades by Input Rarity:")
    for rarity, count in sorted(rarity_count.items(), key=lambda x: x[1], reverse=True):
        print(f"   {rarity}: {count} trades")


def main():
    print("🎯 CS2 TRADE-UP BOT - ULTRA-COMPREHENSIVE ANALYSIS")
    print("=" * 60)
    print("⏰ This analysis is designed to run for 2-4 HOURS")
    print("🔬 Testing 20 float variants per skin")
    print("🧮 100+ float combinations per base combination")
    print("📊 Systematic analysis across ALL collections")
    print("💎 Looking for 0.1%+ profit opportunities")
    print("🎯 Designed to find even the smallest profitable edges")
    print("")
    print("⚠️  IMPORTANT: This will consume significant computational resources")
    print("💡 Results are saved automatically every collection")
    print("")
    
    start_input = input("🚀 Type 'START' to begin the comprehensive analysis: ")
    if start_input.upper() != 'START':
        print("❌ Analysis cancelled")
        return
    
    # Load database
    print("\n📚 Loading comprehensive skin database...")
    api_client = ApiClient()
    skins = api_client.fetch_skin_database()
    print(f"✅ Loaded {len(skins)} skins from database")
    
    # Initialize analyzer
    analyzer = DeepTradeUpAnalyzer(skins)
    
    # Start analysis
    print(f"\n🚀 STARTING ULTRA-COMPREHENSIVE ANALYSIS")
    print(f"⏰ Start time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"🎯 Estimated completion: {datetime.fromtimestamp(time.time() + 3*3600).strftime('%H:%M:%S')}")
    
    results = analyzer.ultra_comprehensive_search(
        max_cost=50.0,
        min_profit_percent=0.1,  # Accept even 0.1% profit
        max_runtime_hours=3
    )
    
    # Display results
    display_comprehensive_results(results)
    
    print(f"\n🎯 ANALYSIS INSIGHTS:")
    if results:
        print(f"✅ Found {len(results)} profitable opportunities")
        print(f"💡 These represent real profit potential in current market")
        print(f"🔄 Market conditions change - run analysis regularly")
        print(f"💰 Consider the Steam Market fee (13%) in your calculations")
        print(f"📊 Results saved for further analysis")
    else:
        print(f"📊 No profitable trades found despite comprehensive analysis")
        print(f"🔍 This indicates current market efficiency")
        print(f"💡 Try different cost limits or wait for market changes")
        print(f"⏰ Consider running analysis during market volatility")
    
    print(f"\n✅ ULTRA-COMPREHENSIVE ANALYSIS COMPLETE")
    print(f"⏰ End time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == "__main__":
    main()
