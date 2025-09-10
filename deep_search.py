#!/usr/bin/env python3
"""
Comprehensive CS2 Trade-Up Bot - Deep Analysis Mode

This version performs exhaustive analysis with:
- Multiple float variants per skin
- Thousands of combinations tested systematically  
- Precise probability calculations
- Cross-collection analysis
- Float-based price adjustments
- Will run for hours to find even tiny profitable opportunities
"""

import sys
import os
import time
from datetime import datetime, timedelta

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.api_client import ApiClient
from src.comprehensive_analyzer import ComprehensiveTradeUpAnalyzer, create_comprehensive_search_presets


def display_detailed_results(results: list, preset_name: str):
    """Display detailed results from comprehensive analysis."""
    if not results:
        print(f"❌ No profitable trades found for {preset_name}")
        return
    
    print(f"\n🎉 FOUND {len(results)} PROFITABLE TRADE-UPS - {preset_name.upper()}")
    print("=" * 80)
    
    for i, trade in enumerate(results[:10]):  # Show top 10
        print(f"\n🏆 RANK #{i+1}")
        print(f"   💰 Input Cost: ${trade['input_cost']:.2f}")
        print(f"   📈 Expected Value: ${trade['expected_value']:.2f}")
        print(f"   💵 Net Expected Value: ${trade['net_expected_value']:.2f}")
        print(f"   🎯 Expected Profit: ${trade['expected_profit']:.2f}")
        print(f"   📊 Profit Percentage: {trade['profit_percentage']:.2f}%")
        print(f"   💸 Steam Fee: ${trade['steam_fee']:.2f}")
        print(f"   ⚠️  Risk Probability: {trade['risk_probability']:.1%}")
        print(f"   🚀 Best Case Profit: ${trade['best_case_profit']:.2f}")
        print(f"   📉 Worst Case Loss: ${trade['worst_case_loss']:.2f}")
        
        # Input skins info
        collections = set(skin.collection for skin in trade['input_skins'])
        rarities = set(skin.rarity for skin in trade['input_skins'])
        print(f"   📦 Collections: {', '.join(collections)}")
        print(f"   🎨 Input Rarity: {', '.join(rarities)}")
        print(f"   🔄 Collection Diversity: {trade['collection_diversity']}")
        print(f"   📏 Avg Input Float: {trade['avg_input_float']:.3f}")
        
        # Show top 3 outcomes
        print(f"   🎲 Top Outcomes:")
        top_outcomes = sorted(trade['enhanced_outcomes'], 
                            key=lambda x: x['adjusted_price'], reverse=True)[:3]
        for j, outcome in enumerate(top_outcomes):
            print(f"      {j+1}. {outcome['skin'].name}")
            print(f"         💰 Price: ${outcome['adjusted_price']:.2f} "
                  f"(base: ${outcome['base_price']:.2f})")
            print(f"         🎯 Probability: {outcome['probability']:.1%}")
            print(f"         📏 Float: {outcome['output_float']:.3f} ({outcome['float_quality']})")
            if outcome['price_impact'] > 0:
                print(f"         📈 Float Bonus: +${outcome['price_impact']:.2f}")
        
        print(f"   📊 Total Outcomes Analyzed: {trade['num_outcomes']}")
        print("-" * 60)


def main():
    print("🚀 COMPREHENSIVE CS2 TRADE-UP ANALYZER")
    print("=" * 60)
    print("⚠️  WARNING: This will run for HOURS and test thousands of combinations!")
    print("🎯 This mode finds even tiny profitable opportunities (0.1%+ profit)")
    print("🔬 Deep analysis with multiple float variants and precise calculations")
    print("")
    
    # Load comprehensive database
    print("📚 Loading comprehensive skin database...")
    start_load = time.time()
    api_client = ApiClient()
    skins = api_client.fetch_skin_database()
    load_time = time.time() - start_load
    
    print(f"✅ Database loaded in {load_time:.1f}s: {len(skins)} skins")
    
    # Show database statistics
    collections = set(skin.collection for skin in skins)
    rarities = {}
    price_ranges = {'<$1': 0, '$1-$5': 0, '$5-$25': 0, '$25-$100': 0, '$100+': 0}
    
    for skin in skins:
        rarities[skin.rarity] = rarities.get(skin.rarity, 0) + 1
        
        if skin.price < 1:
            price_ranges['<$1'] += 1
        elif skin.price < 5:
            price_ranges['$1-$5'] += 1
        elif skin.price < 25:
            price_ranges['$5-$25'] += 1
        elif skin.price < 100:
            price_ranges['$25-$100'] += 1
        else:
            price_ranges['$100+'] += 1
    
    print(f"\n📊 DATABASE STATISTICS:")
    print(f"   📦 Collections: {len(collections)}")
    print(f"   🎨 Rarity Distribution:")
    for rarity, count in sorted(rarities.items()):
        print(f"      {rarity}: {count} skins")
    print(f"   💰 Price Distribution:")
    for price_range, count in price_ranges.items():
        print(f"      {price_range}: {count} skins")
    
    # Initialize comprehensive analyzer
    print(f"\n🔬 Initializing comprehensive analyzer...")
    analyzer = ComprehensiveTradeUpAnalyzer(skins)
    
    # Get search presets
    presets = create_comprehensive_search_presets()
    
    print(f"\n🎯 AVAILABLE SEARCH MODES:")
    print(f"   1. micro_profits    - Find 0.5%+ profits, $10 max cost (1 hour)")
    print(f"   2. small_profits    - Find 1%+ profits, $25 max cost (1.5 hours)")  
    print(f"   3. medium_profits   - Find 2%+ profits, $50 max cost (2 hours)")
    print(f"   4. deep_analysis    - Find 0.1%+ profits, $100 max cost (3 hours)")
    
    # Let user choose or run all
    print(f"\n🚀 Starting DEEP ANALYSIS mode (most comprehensive)")
    print(f"⏰ This will run for up to 3 hours...")
    print(f"🎯 Testing 15,000+ combinations per collection group")
    print(f"📊 20 float variants per skin")
    print(f"💎 Will find even tiny profitable opportunities!")
    
    # Confirm before starting
    print(f"\n⚠️  This is a long-running process. Starting in 5 seconds...")
    time.sleep(5)
    
    all_results = {}
    total_start_time = time.time()
    
    # Run deep analysis
    preset_name = "deep_analysis"
    criteria = presets[preset_name]
    
    print(f"\n" + "="*80)
    print(f"🔍 STARTING {preset_name.upper()} SEARCH")
    print(f"="*80)
    
    estimated_end = datetime.now() + timedelta(hours=criteria.timeout_hours)
    print(f"🕐 Start time: {datetime.now().strftime('%H:%M:%S')}")
    print(f"🕐 Estimated completion: {estimated_end.strftime('%H:%M:%S')}")
    
    try:
        results = analyzer.comprehensive_search(criteria)
        all_results[preset_name] = results
        
        # Display results immediately
        display_detailed_results(results, preset_name)
        
    except KeyboardInterrupt:
        print(f"\n⚠️  Search interrupted by user")
        print(f"📊 Partial results from {analyzer.combinations_tested} combinations:")
        results = []  # Would need to get partial results
    except Exception as e:
        print(f"❌ Error during {preset_name}: {e}")
        import traceback
        traceback.print_exc()
    
    # Final summary
    total_time = time.time() - total_start_time
    total_profitable = sum(len(results) for results in all_results.values())
    total_tested = analyzer.combinations_tested
    
    print(f"\n" + "="*80)
    print(f"🏁 COMPREHENSIVE ANALYSIS COMPLETE")
    print(f"="*80)
    print(f"⏰ Total Runtime: {total_time/3600:.2f} hours")
    print(f"📊 Total Combinations Tested: {total_tested:,}")
    print(f"🎯 Total Profitable Trades Found: {total_profitable}")
    print(f"📈 Overall Success Rate: {total_profitable/total_tested*100:.4f}%")
    
    if total_profitable > 0:
        print(f"\n🎉 SUCCESS! Found profitable trade-up opportunities!")
        print(f"💡 Even small profits can be scaled up with multiple trades")
        print(f"🔄 Market conditions change - run again periodically")
    else:
        print(f"\n🤔 No profitable trades found in this analysis")
        print(f"💡 This is actually realistic - most trade-ups are not profitable")
        print(f"🕐 Try running again later when market prices change")
        print(f"📊 The analysis was thorough: {total_tested:,} combinations tested!")
    
    print(f"\n📝 Analysis log:")
    print(f"   Database: {len(skins)} skins across {len(collections)} collections")
    print(f"   Float variants: 20 per skin = {len(skins) * 20:,} total variants")
    print(f"   Precision: Enhanced outcome analysis with Steam fees")
    print(f"   Coverage: Consumer Grade → Restricted rarity progression")


if __name__ == "__main__":
    main()
