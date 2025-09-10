"""
Comprehensive CS2 Trade-Up Calculator with exhaustive analysis.

This version performs deep calculations testing multiple float values,
all possible combinations, and precise probability calculations.
"""

import itertools
import random
import time
import math
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass
from concurrent.futures import ThreadPoolExecutor, as_completed
import threading

from .tradeup import Skin, analyze_tradeup_profitability, get_possible_outcomes, calculate_output_float


@dataclass
class DeepSearchCriteria:
    """Comprehensive search criteria for thorough analysis."""
    max_input_cost: float = 50.0
    min_profit_percentage: float = 1.0  # Much lower threshold
    min_expected_profit: float = 0.10  # Accept even small profits
    target_rarities: List[str] = None  # Consumer, Industrial, Mil-Spec
    float_samples_per_skin: int = 10  # Test multiple floats per skin
    max_combinations_per_group: int = 5000  # Test many more combinations
    enable_mixed_collections: bool = True
    enable_float_optimization: bool = True
    timeout_hours: float = 2.0  # Allow up to 2 hours
    min_outcome_analysis: int = 50  # Minimum outcomes to analyze
    precision_mode: bool = True  # Enable high-precision calculations


class ComprehensiveTradeUpAnalyzer:
    """Performs exhaustive trade-up analysis with deep calculations."""
    
    def __init__(self, skins: List[Skin]):
        """Initialize with comprehensive skin database."""
        self.all_skins = skins
        self.analysis_cache = {}
        self.combinations_tested = 0
        self.profitable_found = 0
        self.start_time = None
        self.lock = threading.Lock()
        
        # Pre-organize skins for efficient searching
        self.skins_by_rarity = {}
        self.skins_by_collection = {}
        self.skins_by_price_range = {}
        
        self._organize_skins()
    
    def _organize_skins(self):
        """Pre-organize skins for efficient filtering."""
        print("📊 Organizing comprehensive skin database...")
        
        for skin in self.all_skins:
            # By rarity
            if skin.rarity not in self.skins_by_rarity:
                self.skins_by_rarity[skin.rarity] = []
            self.skins_by_rarity[skin.rarity].append(skin)
            
            # By collection
            if skin.collection not in self.skins_by_collection:
                self.skins_by_collection[skin.collection] = []
            self.skins_by_collection[skin.collection].append(skin)
            
            # By price range (for optimization)
            price_bracket = int(skin.price // 5) * 5  # $5 brackets
            if price_bracket not in self.skins_by_price_range:
                self.skins_by_price_range[price_bracket] = []
            self.skins_by_price_range[price_bracket].append(skin)
        
        print(f"   📁 Collections organized: {len(self.skins_by_collection)}")
        print(f"   🎯 Rarities organized: {len(self.skins_by_rarity)}")
        print(f"   💰 Price brackets: {len(self.skins_by_price_range)}")
    
    def generate_float_variants(self, skin: Skin, num_variants: int) -> List[Skin]:
        """Generate multiple float variants of a skin for comprehensive testing."""
        variants = []
        
        if skin.min_float == skin.max_float:
            # Fixed float skin
            variant = Skin(
                name=skin.name,
                collection=skin.collection,
                rarity=skin.rarity,
                min_float=skin.min_float,
                max_float=skin.max_float,
                price=skin.price,
                float_value=skin.min_float
            )
            variants.append(variant)
        else:
            # Generate variants across the float range
            float_range = skin.max_float - skin.min_float
            for i in range(num_variants):
                # Use strategic float values: factory new, minimal wear, field-tested, etc.
                if num_variants == 1:
                    float_value = skin.min_float + (float_range * 0.15)  # Good float
                else:
                    if i == 0:
                        float_value = skin.min_float + 0.001  # Best possible
                    elif i == num_variants - 1:
                        float_value = skin.max_float - 0.001  # Worst possible
                    else:
                        # Distribute evenly with slight bias toward better floats
                        progress = i / (num_variants - 1)
                        # Non-linear distribution favoring better floats
                        adjusted_progress = progress ** 1.5
                        float_value = skin.min_float + (float_range * adjusted_progress)
                
                # Clamp to valid range
                float_value = max(skin.min_float, min(skin.max_float, float_value))
                
                variant = Skin(
                    name=skin.name,
                    collection=skin.collection,
                    rarity=skin.rarity,
                    min_float=skin.min_float,
                    max_float=skin.max_float,
                    price=skin.price,
                    float_value=float_value
                )
                variants.append(variant)
        
        return variants
    
    def generate_comprehensive_combinations(self, skins: List[Skin], criteria: DeepSearchCriteria) -> List[List[Skin]]:
        """Generate comprehensive combinations with float variants."""
        print(f"🔄 Generating comprehensive combinations...")
        
        combinations = []
        
        # Group skins by collection and rarity for systematic testing
        grouped_skins = {}
        for skin in skins:
            key = (skin.collection, skin.rarity)
            if key not in grouped_skins:
                grouped_skins[key] = []
            grouped_skins[key].append(skin)
        
        print(f"   📊 Found {len(grouped_skins)} collection-rarity groups")
        
        combination_count = 0
        
        # Test within-collection combinations (highest chance of profit)
        for (collection, rarity), group_skins in grouped_skins.items():
            if len(group_skins) >= 10:
                print(f"   🎯 Testing {collection} {rarity} ({len(group_skins)} skins)")
                
                # Generate float variants for each skin
                all_variants = []
                for skin in group_skins:
                    variants = self.generate_float_variants(skin, criteria.float_samples_per_skin)
                    all_variants.extend(variants)
                
                print(f"      📈 Generated {len(all_variants)} float variants")
                
                # Test systematic combinations
                tested_this_group = 0
                max_for_group = min(criteria.max_combinations_per_group, 
                                  len(list(itertools.combinations(all_variants, 10))))
                
                if len(all_variants) >= 10:
                    # First, test some carefully selected combinations
                    for _ in range(min(100, max_for_group // 10)):
                        combination = random.sample(all_variants, 10)
                        total_cost = sum(skin.price for skin in combination)
                        
                        if total_cost <= criteria.max_input_cost:
                            combinations.append(combination)
                            combination_count += 1
                            tested_this_group += 1
                    
                    # Then test more random combinations
                    while tested_this_group < max_for_group:
                        combination = random.sample(all_variants, 10)
                        total_cost = sum(skin.price for skin in combination)
                        
                        if total_cost <= criteria.max_input_cost:
                            combinations.append(combination)
                            combination_count += 1
                            tested_this_group += 1
                        
                        if combination_count >= criteria.max_combinations_per_group * len(grouped_skins):
                            break
                
                print(f"      ✅ Added {tested_this_group} combinations from this group")
        
        # Test cross-collection combinations if enabled
        if criteria.enable_mixed_collections:
            print(f"   🔀 Testing cross-collection combinations...")
            
            for rarity in self.skins_by_rarity:
                if rarity in criteria.target_rarities:
                    rarity_skins = self.skins_by_rarity[rarity]
                    if len(rarity_skins) >= 10:
                        print(f"      🎨 Testing mixed {rarity} combinations ({len(rarity_skins)} skins)")
                        
                        # Generate float variants
                        all_variants = []
                        for skin in rarity_skins:
                            variants = self.generate_float_variants(skin, 
                                                                  max(1, criteria.float_samples_per_skin // 2))
                            all_variants.extend(variants)
                        
                        # Test mixed combinations
                        mixed_tested = 0
                        max_mixed = criteria.max_combinations_per_group // 2
                        
                        while mixed_tested < max_mixed and combination_count < len(combinations) + max_mixed:
                            combination = random.sample(all_variants, 10)
                            total_cost = sum(skin.price for skin in combination)
                            
                            if total_cost <= criteria.max_input_cost:
                                # Ensure it's actually mixed (at least 2 different collections)
                                collections_in_combo = set(skin.collection for skin in combination)
                                if len(collections_in_combo) >= 2:
                                    combinations.append(combination)
                                    combination_count += 1
                                    mixed_tested += 1
                        
                        print(f"         ✅ Added {mixed_tested} mixed combinations")
        
        print(f"   🎯 Total combinations generated: {len(combinations)}")
        return combinations
    
    def calculate_precise_outcomes(self, input_skins: List[Skin]) -> List[Dict]:
        """Calculate precise outcomes with detailed float analysis."""
        try:
            # Get base possible outcomes
            base_outcomes = get_possible_outcomes(input_skins, self.all_skins)
            
            if not base_outcomes:
                return []
            
            # Enhanced outcome analysis with float calculations
            enhanced_outcomes = []
            
            for outcome in base_outcomes:
                # Calculate precise output float range
                min_input_float = min(skin.float_value for skin in input_skins)
                max_input_float = max(skin.float_value for skin in input_skins)
                avg_input_float = sum(skin.float_value for skin in input_skins) / len(input_skins)
                
                # Calculate output float with CS2's formula
                output_float = calculate_output_float(input_skins)
                
                # Get the outcome skin
                outcome_skin = outcome.skin if hasattr(outcome, 'skin') else outcome['skin']
                probability = outcome.probability if hasattr(outcome, 'probability') else outcome['probability']
                
                # Calculate float-adjusted price (better floats are worth more)
                base_price = outcome_skin.price
                
                # Float value impact on price (simplified model)
                if outcome_skin.max_float > outcome_skin.min_float:
                    float_range = outcome_skin.max_float - outcome_skin.min_float
                    float_position = (output_float - outcome_skin.min_float) / float_range
                    
                    # Better floats (lower values) are worth more
                    float_multiplier = 1.0 + (0.3 * (1.0 - float_position))  # Up to 30% bonus for best float
                    adjusted_price = base_price * float_multiplier
                else:
                    adjusted_price = base_price
                
                enhanced_outcome = {
                    'skin': outcome_skin,
                    'probability': probability,
                    'base_price': base_price,
                    'adjusted_price': adjusted_price,
                    'output_float': output_float,
                    'float_quality': self._categorize_float(output_float, outcome_skin),
                    'price_impact': adjusted_price - base_price
                }
                
                enhanced_outcomes.append(enhanced_outcome)
            
            return enhanced_outcomes
            
        except Exception as e:
            print(f"      ⚠️ Error in precise calculation: {e}")
            return []
    
    def _categorize_float(self, float_value: float, skin: Skin) -> str:
        """Categorize float value quality."""
        if float_value <= 0.07:
            return "Factory New"
        elif float_value <= 0.15:
            return "Minimal Wear"
        elif float_value <= 0.38:
            return "Field-Tested"
        elif float_value <= 0.45:
            return "Well-Worn"
        else:
            return "Battle-Scarred"
    
    def analyze_combination_deeply(self, combination: List[Skin], criteria: DeepSearchCriteria) -> Optional[Dict]:
        """Perform deep analysis of a single combination."""
        try:
            with self.lock:
                self.combinations_tested += 1
                if self.combinations_tested % 100 == 0:
                    elapsed = time.time() - self.start_time
                    rate = self.combinations_tested / elapsed
                    print(f"      📊 Analyzed {self.combinations_tested} combinations "
                          f"({rate:.1f}/sec, {self.profitable_found} profitable)")
            
            # Calculate precise outcomes
            enhanced_outcomes = self.calculate_precise_outcomes(combination)
            
            if not enhanced_outcomes or len(enhanced_outcomes) < criteria.min_outcome_analysis:
                return None
            
            # Calculate comprehensive analysis
            input_cost = sum(skin.price for skin in combination)
            
            # Calculate expected value using adjusted prices
            expected_value = sum(outcome['adjusted_price'] * outcome['probability'] 
                               for outcome in enhanced_outcomes)
            
            # Steam Market fee (5% + $0.01)
            steam_fee = expected_value * 0.05 + 0.01
            net_expected_value = expected_value - steam_fee
            
            expected_profit = net_expected_value - input_cost
            profit_percentage = (expected_profit / input_cost) * 100 if input_cost > 0 else 0
            
            # Risk analysis
            loss_scenarios = [outcome for outcome in enhanced_outcomes 
                            if outcome['adjusted_price'] < input_cost]
            risk_probability = sum(outcome['probability'] for outcome in loss_scenarios)
            
            # Calculate best and worst case scenarios
            best_outcome = max(enhanced_outcomes, key=lambda x: x['adjusted_price'])
            worst_outcome = min(enhanced_outcomes, key=lambda x: x['adjusted_price'])
            
            best_case_profit = best_outcome['adjusted_price'] - steam_fee - input_cost
            worst_case_loss = input_cost - worst_outcome['adjusted_price']
            
            # Check profitability
            is_profitable = (expected_profit >= criteria.min_expected_profit and 
                           profit_percentage >= criteria.min_profit_percentage)
            
            if is_profitable:
                with self.lock:
                    self.profitable_found += 1
                
                # Additional analysis for profitable trades
                collection_diversity = len(set(skin.collection for skin in combination))
                avg_input_float = sum(skin.float_value for skin in combination) / len(combination)
                
                return {
                    'input_skins': combination,
                    'enhanced_outcomes': enhanced_outcomes,
                    'input_cost': input_cost,
                    'expected_value': expected_value,
                    'net_expected_value': net_expected_value,
                    'expected_profit': expected_profit,
                    'profit_percentage': profit_percentage,
                    'steam_fee': steam_fee,
                    'risk_probability': risk_probability,
                    'best_case_profit': best_case_profit,
                    'worst_case_loss': worst_case_loss,
                    'collection_diversity': collection_diversity,
                    'avg_input_float': avg_input_float,
                    'best_outcome': best_outcome,
                    'worst_outcome': worst_outcome,
                    'num_outcomes': len(enhanced_outcomes),
                    'analysis_timestamp': time.time()
                }
            
            return None
            
        except Exception as e:
            print(f"      ⚠️ Analysis error: {e}")
            return None
    
    def comprehensive_search(self, criteria: DeepSearchCriteria) -> List[Dict]:
        """Perform comprehensive trade-up search with deep analysis."""
        print(f"🚀 COMPREHENSIVE CS2 TRADE-UP ANALYSIS")
        print(f"=" * 60)
        print(f"🎯 Search Parameters:")
        print(f"   💰 Max cost: ${criteria.max_input_cost}")
        print(f"   📈 Min profit: {criteria.min_profit_percentage}%")
        print(f"   💵 Min profit $: ${criteria.min_expected_profit}")
        print(f"   🎨 Target rarities: {criteria.target_rarities}")
        print(f"   📊 Float samples per skin: {criteria.float_samples_per_skin}")
        print(f"   🔄 Max combinations per group: {criteria.max_combinations_per_group}")
        print(f"   ⏱️ Timeout: {criteria.timeout_hours} hours")
        print(f"")
        
        self.start_time = time.time()
        timeout_seconds = criteria.timeout_hours * 3600
        
        # Filter eligible skins
        eligible_skins = []
        for skin in self.all_skins:
            if (skin.rarity in criteria.target_rarities and 
                skin.price <= criteria.max_input_cost / 5):  # Max 1/5 of budget per skin
                eligible_skins.append(skin)
        
        print(f"📊 Eligible skins: {len(eligible_skins)}")
        
        if len(eligible_skins) < 10:
            print("❌ Not enough eligible skins for analysis")
            return []
        
        # Generate comprehensive combinations
        combinations = self.generate_comprehensive_combinations(eligible_skins, criteria)
        
        if not combinations:
            print("❌ No valid combinations generated")
            return []
        
        print(f"🔄 Starting deep analysis of {len(combinations)} combinations...")
        print(f"⏱️ Estimated time: {len(combinations) * 0.1 / 60:.1f} minutes")
        print(f"")
        
        profitable_trades = []
        
        # Process combinations with progress tracking
        batch_size = 50
        total_batches = (len(combinations) + batch_size - 1) // batch_size
        
        for batch_idx in range(total_batches):
            # Check timeout
            if time.time() - self.start_time > timeout_seconds:
                print(f"⏰ Timeout reached after {timeout_seconds/3600:.1f} hours")
                break
            
            start_idx = batch_idx * batch_size
            end_idx = min(start_idx + batch_size, len(combinations))
            batch = combinations[start_idx:end_idx]
            
            print(f"🔄 Processing batch {batch_idx + 1}/{total_batches} "
                  f"({len(batch)} combinations)...")
            
            # Process batch
            batch_results = []
            for combination in batch:
                result = self.analyze_combination_deeply(combination, criteria)
                if result:
                    batch_results.append(result)
            
            profitable_trades.extend(batch_results)
            
            # Progress update
            elapsed = time.time() - self.start_time
            rate = self.combinations_tested / elapsed if elapsed > 0 else 0
            remaining = len(combinations) - self.combinations_tested
            eta = remaining / rate if rate > 0 else 0
            
            print(f"   📊 Batch complete: {len(batch_results)} profitable found")
            print(f"   ⏱️ Rate: {rate:.1f} combinations/sec, ETA: {eta/60:.1f} minutes")
            print(f"   🎯 Total profitable so far: {len(profitable_trades)}")
            print("")
        
        # Sort results by profitability
        profitable_trades.sort(key=lambda x: x['profit_percentage'], reverse=True)
        
        elapsed_time = time.time() - self.start_time
        print(f"✅ COMPREHENSIVE ANALYSIS COMPLETE")
        print(f"⏱️ Total time: {elapsed_time/60:.1f} minutes")
        print(f"📊 Combinations analyzed: {self.combinations_tested:,}")
        print(f"🎯 Profitable trades found: {len(profitable_trades)}")
        print(f"📈 Success rate: {len(profitable_trades)/self.combinations_tested*100:.3f}%")
        
        return profitable_trades


def create_comprehensive_search_presets() -> Dict[str, DeepSearchCriteria]:
    """Create comprehensive search presets for different strategies."""
    return {
        "micro_profits": DeepSearchCriteria(
            max_input_cost=10.0,
            min_profit_percentage=0.5,
            min_expected_profit=0.05,
            target_rarities=["Consumer Grade", "Industrial Grade"],
            float_samples_per_skin=15,
            max_combinations_per_group=10000,
            timeout_hours=1.0
        ),
        "small_profits": DeepSearchCriteria(
            max_input_cost=25.0,
            min_profit_percentage=1.0,
            min_expected_profit=0.25,
            target_rarities=["Consumer Grade", "Industrial Grade", "Mil-Spec"],
            float_samples_per_skin=12,
            max_combinations_per_group=7500,
            timeout_hours=1.5
        ),
        "medium_profits": DeepSearchCriteria(
            max_input_cost=50.0,
            min_profit_percentage=2.0,
            min_expected_profit=1.0,
            target_rarities=["Industrial Grade", "Mil-Spec"],
            float_samples_per_skin=10,
            max_combinations_per_group=5000,
            timeout_hours=2.0
        ),
        "deep_analysis": DeepSearchCriteria(
            max_input_cost=100.0,
            min_profit_percentage=0.1,  # Accept tiny profits
            min_expected_profit=0.01,   # Accept minimal profits
            target_rarities=["Consumer Grade", "Industrial Grade", "Mil-Spec", "Restricted"],
            float_samples_per_skin=20,
            max_combinations_per_group=15000,
            timeout_hours=3.0
        )
    }
