"""
Automatic Trade-Up Finder for CS2 Trade-Up Bot.

This module automatically searches for profitable trade-up combinations
using various search strategies and optimization algorithms.
"""

import itertools
import multiprocessing
import random
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

from .tradeup import Skin, analyze_tradeup_profitability, get_possible_outcomes


@dataclass
class SearchCriteria:
    """Criteria for filtering and searching trade-up combinations."""
    max_input_cost: float = 100.0  # Maximum total cost of input skins
    min_profit_percentage: float = 25.0  # Minimum profit percentage
    min_expected_profit: float = 5.0  # Minimum expected profit in dollars
    max_risk_percentage: float = 70.0  # Maximum risk of loss
    preferred_collections: List[str] = field(default_factory=list)  # Preferred collections
    excluded_collections: List[str] = field(default_factory=list)  # Collections to exclude
    max_skin_price: float = 50.0  # Maximum price per individual skin
    min_skin_price: float = 0.10  # Minimum price per individual skin
    target_rarity: Optional[str] = None  # Target input rarity (Consumer Grade, Industrial Grade, etc.)
    max_processes: int = 4  # Maximum number of parallel processes
    timeout_seconds: int = 300  # Search timeout in seconds
    sample_size: int = 1000  # Number of combinations to sample


@dataclass
class TradeUpResult:
    """Result of a profitable trade-up search."""
    input_skins: List[Dict]  # Serializable skin data
    input_cost: float
    expected_value: float
    expected_profit: float
    profit_percentage: float
    risk_score: float  # Probability of losing money
    best_case_profit: float
    worst_case_loss: float
    num_outcomes: int
    collections_used: List[str]
    timestamp: float


class AutomaticTradeUpFinder:
    """Automatically finds profitable trade-up combinations."""
    
    def __init__(self, skin_database):
        """
        Initialize the automatic finder.
        
        Args:
            skin_database: Database of CS2 skins (SkinDatabase object or list of Skin objects)
        """
        if hasattr(skin_database, 'get_all_skins'):
            # It's a SkinDatabase object
            self.skin_db = skin_database
            self.all_skins = skin_database.get_all_skins()
        else:
            # It's a list of Skin objects
            self.skin_db = None
            self.all_skins = skin_database
        self.results_cache = {}
import multiprocessing as mp
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass, asdict
import time
import json
from concurrent.futures import ProcessPoolExecutor, as_completed

from .tradeup import Skin, analyze_tradeup_profitability, get_possible_outcomes
from .api_client import SkinDatabase


@dataclass
class SearchCriteria:
    """Criteria for searching profitable trade-ups."""
    max_input_cost: float = 100.0
    min_profit_percentage: float = 5.0
    min_profit_amount: float = 1.0
    max_risk_tolerance: float = 0.8  # Max probability of losing money
    collections: Optional[List[str]] = None  # Specific collections to include
    excluded_collections: Optional[List[str]] = None
    input_rarity: str = "Mil-Spec"  # Starting rarity
    max_combinations: int = 10000  # Limit search space
    min_skin_price: float = 0.1
    max_skin_price: float = 50.0


@dataclass
class TradeUpResult:
    """Result of a profitable trade-up search."""
    input_skins: List[Dict]  # Serializable skin data
    input_cost: float
    expected_value: float
    expected_profit: float
    profit_percentage: float
    risk_score: float  # Probability of losing money
    best_case_profit: float
    worst_case_loss: float
    num_outcomes: int
    collections_used: List[str]
    timestamp: float


class AutomaticTradeUpFinder:
    """Automatically finds profitable trade-up combinations."""
    
    def __init__(self, skin_database):
        """
        Initialize the automatic finder.
        
        Args:
            skin_database: Database of CS2 skins (SkinDatabase object or list of Skin objects)
        """
        if hasattr(skin_database, 'get_all_skins'):
            # It's a SkinDatabase object
            self.skin_db = skin_database
            self.all_skins = skin_database.get_all_skins()
        else:
            # It's a list of Skin objects
            self.skin_db = None
            self.all_skins = skin_database
        self.results_cache = {}
        
    def filter_skins_by_criteria(self, criteria: SearchCriteria) -> List[Skin]:
        """
        Filter skins based on search criteria.
        
        Args:
            criteria: Search criteria
            
        Returns:
            Filtered list of skins
        """
        filtered_skins = []
        
        for skin in self.all_skins:
            # Check rarity
            if skin.rarity != criteria.input_rarity:
                continue
                
            # Check price range
            if not (criteria.min_skin_price <= skin.price <= criteria.max_skin_price):
                continue
                
            # Check collections
            if criteria.collections and skin.collection not in criteria.collections:
                continue
                
            if criteria.excluded_collections and skin.collection in criteria.excluded_collections:
                continue
                
            filtered_skins.append(skin)
        
        return filtered_skins
    
    def generate_combinations(self, skins: List[Skin], criteria: SearchCriteria) -> List[List[Skin]]:
        """
        Generate trade-up combinations to test.
        
        Args:
            skins: Available skins
            criteria: Search criteria
            
        Returns:
            List of 10-skin combinations
        """
        combinations = []
        
        # Group skins by collection for better probability distribution
        collections = {}
        for skin in skins:
            if skin.collection not in collections:
                collections[skin.collection] = []
            collections[skin.collection].append(skin)
        
        collection_names = list(collections.keys())
        
        # Strategy 1: Single collection trade-ups
        for collection in collection_names:
            if len(collections[collection]) >= 10:
                # Try different combinations within the same collection
                for combo in itertools.combinations(collections[collection], 10):
                    total_cost = sum(skin.price for skin in combo)
                    if total_cost <= criteria.max_input_cost:
                        # Add float values (use average for each skin)
                        combo_with_floats = []
                        for skin in combo:
                            skin_copy = Skin(
                                name=skin.name,
                                collection=skin.collection,
                                rarity=skin.rarity,
                                min_float=skin.min_float,
                                max_float=skin.max_float,
                                price=skin.price,
                                float_value=(skin.min_float + skin.max_float) / 2
                            )
                            combo_with_floats.append(skin_copy)
                        
                        combinations.append(combo_with_floats)
                        
                        if len(combinations) >= criteria.max_combinations // 2:
                            break
        
        # Strategy 2: Multi-collection trade-ups (better profit potential)
        if len(collection_names) >= 2:
            for num_collections in range(2, min(4, len(collection_names) + 1)):
                for collection_combo in itertools.combinations(collection_names, num_collections):
                    # Distribute 10 skins across these collections
                    distributions = self._generate_distributions(10, num_collections)
                    
                    for distribution in distributions:
                        if len(combinations) >= criteria.max_combinations:
                            break
                            
                        try:
                            combo = []
                            total_cost = 0
                            
                            for i, (collection, count) in enumerate(zip(collection_combo, distribution)):
                                if count == 0:
                                    continue
                                    
                                available_skins = collections[collection]
                                if len(available_skins) < count:
                                    break
                                    
                                # Select cheapest skins from this collection
                                sorted_skins = sorted(available_skins, key=lambda x: x.price)
                                selected = sorted_skins[:count]
                                
                                for skin in selected:
                                    skin_copy = Skin(
                                        name=skin.name,
                                        collection=skin.collection,
                                        rarity=skin.rarity,
                                        min_float=skin.min_float,
                                        max_float=skin.max_float,
                                        price=skin.price,
                                        float_value=(skin.min_float + skin.max_float) / 2
                                    )
                                    combo.append(skin_copy)
                                    total_cost += skin.price
                            
                            if len(combo) == 10 and total_cost <= criteria.max_input_cost:
                                combinations.append(combo)
                                
                        except Exception:
                            continue
        
        return combinations[:criteria.max_combinations]
    
    def _generate_distributions(self, total: int, num_groups: int) -> List[List[int]]:
        """Generate ways to distribute 'total' items across 'num_groups' groups."""
        if num_groups == 1:
            return [[total]]
        
        distributions = []
        for first_group in range(1, total - num_groups + 2):
            remaining_total = total - first_group
            remaining_groups = num_groups - 1
            
            for sub_distribution in self._generate_distributions(remaining_total, remaining_groups):
                distributions.append([first_group] + sub_distribution)
        
        return distributions
    
    def evaluate_combination(self, combination: List[Skin], criteria: SearchCriteria) -> Optional[TradeUpResult]:
        """
        Evaluate a single trade-up combination.
        
        Args:
            combination: 10 skins for trade-up
            criteria: Search criteria
            
        Returns:
            TradeUpResult if profitable, None otherwise
        """
        try:
            # Calculate possible outcomes
            outcomes = get_possible_outcomes(combination, self.all_skins)
            
            if not outcomes:
                return None
            
            # Analyze profitability
            analysis = analyze_tradeup_profitability(combination, outcomes)
            
            # Check if meets criteria
            if analysis['expected_profit'] < criteria.min_profit_amount:
                return None
                
            if analysis['profit_percentage'] < criteria.min_profit_percentage:
                return None
            
            # Calculate risk score (probability of losing money)
            losing_outcomes = [o for o in outcomes if o.skin.price * 0.87 < analysis['input_cost']]
            risk_score = sum(o.probability for o in losing_outcomes)
            
            if risk_score > criteria.max_risk_tolerance:
                return None
            
            # Calculate best/worst case scenarios
            best_case = max(outcomes, key=lambda x: x.skin.price)
            worst_case = min(outcomes, key=lambda x: x.skin.price)
            
            best_case_profit = (best_case.skin.price * 0.87) - analysis['input_cost']
            worst_case_loss = analysis['input_cost'] - (worst_case.skin.price * 0.87)
            
            # Get collections used
            collections_used = list(set(skin.collection for skin in combination))
            
            return TradeUpResult(
                input_skins=[asdict(skin) for skin in combination],
                input_cost=analysis['input_cost'],
                expected_value=analysis['expected_value'],
                expected_profit=analysis['expected_profit'],
                profit_percentage=analysis['profit_percentage'],
                risk_score=risk_score,
                best_case_profit=best_case_profit,
                worst_case_loss=worst_case_loss,
                num_outcomes=len(outcomes),
                collections_used=collections_used,
                timestamp=time.time()
            )
            
        except Exception:
            return None
    
    def search_profitable_tradeups(self, criteria: SearchCriteria, max_workers: int = None) -> List[TradeUpResult]:
        """
        Search for profitable trade-ups using multiple processes.
        
        Args:
            criteria: Search criteria
            max_workers: Number of worker processes (default: CPU count)
            
        Returns:
            List of profitable trade-up results
        """
        print(f"Starting automatic trade-up search...")
        print(f"Criteria: {criteria.input_rarity} → {criteria.min_profit_percentage:.1f}% profit, max cost ${criteria.max_input_cost:.2f}")
        
        # Filter skins
        filtered_skins = self.filter_skins_by_criteria(criteria)
        print(f"Found {len(filtered_skins)} {criteria.input_rarity} skins to work with")
        
        if len(filtered_skins) < 10:
            print("Not enough skins to create trade-ups!")
            return []
        
        # Generate combinations
        print("Generating trade-up combinations...")
        combinations = self.generate_combinations(filtered_skins, criteria)
        print(f"Generated {len(combinations)} combinations to evaluate")
        
        if not combinations:
            return []
        
        # Evaluate combinations
        profitable_results = []
        
        if max_workers is None:
            max_workers = min(mp.cpu_count(), 4)  # Limit to 4 processes
        
        print(f"Evaluating combinations using {max_workers} worker processes...")
        
        # Use multiprocessing for faster evaluation
        with ProcessPoolExecutor(max_workers=max_workers) as executor:
            # Submit all tasks
            future_to_combo = {
                executor.submit(self._evaluate_combination_worker, combo, criteria): combo
                for combo in combinations
            }
            
            # Collect results
            completed = 0
            for future in as_completed(future_to_combo):
                completed += 1
                if completed % 100 == 0:
                    print(f"Evaluated {completed}/{len(combinations)} combinations...")
                
                try:
                    result = future.result()
                    if result:
                        profitable_results.append(result)
                except Exception as e:
                    # Skip failed evaluations
                    continue
        
        # Sort by profit percentage
        profitable_results.sort(key=lambda x: x.profit_percentage, reverse=True)
        
        print(f"\n🎉 Found {len(profitable_results)} profitable trade-ups!")
        return profitable_results
    
    def _evaluate_combination_worker(self, combination: List[Skin], criteria: SearchCriteria) -> Optional[TradeUpResult]:
        """Worker function for multiprocessing evaluation."""
        try:
            # Recreate database connection in worker process
            skin_db = SkinDatabase(self.skin_db.db_path)
            all_skins = skin_db.get_all_skins()
            
            # Calculate possible outcomes
            outcomes = get_possible_outcomes(combination, all_skins)
            
            if not outcomes:
                skin_db.close()
                return None
            
            # Analyze profitability
            analysis = analyze_tradeup_profitability(combination, outcomes)
            
            skin_db.close()
            
            # Check if meets criteria
            if analysis['expected_profit'] < criteria.min_profit_amount:
                return None
                
            if analysis['profit_percentage'] < criteria.min_profit_percentage:
                return None
            
            # Calculate risk score
            losing_outcomes = [o for o in outcomes if o.skin.price * 0.87 < analysis['input_cost']]
            risk_score = sum(o.probability for o in losing_outcomes)
            
            if risk_score > criteria.max_risk_tolerance:
                return None
            
            # Calculate best/worst case
            best_case = max(outcomes, key=lambda x: x.skin.price)
            worst_case = min(outcomes, key=lambda x: x.skin.price)
            
            best_case_profit = (best_case.skin.price * 0.87) - analysis['input_cost']
            worst_case_loss = analysis['input_cost'] - (worst_case.skin.price * 0.87)
            
            collections_used = list(set(skin.collection for skin in combination))
            
            return TradeUpResult(
                input_skins=[asdict(skin) for skin in combination],
                input_cost=analysis['input_cost'],
                expected_value=analysis['expected_value'],
                expected_profit=analysis['expected_profit'],
                profit_percentage=analysis['profit_percentage'],
                risk_score=risk_score,
                best_case_profit=best_case_profit,
                worst_case_loss=worst_case_loss,
                num_outcomes=len(outcomes),
                collections_used=collections_used,
                timestamp=time.time()
            )
            
        except Exception:
            return None
    
    def save_results(self, results: List[TradeUpResult], filepath: str):
        """Save search results to file."""
        data = {
            'timestamp': time.time(),
            'total_results': len(results),
            'results': [asdict(result) for result in results]
        }
        
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"Results saved to {filepath}")
    
    def load_results(self, filepath: str) -> List[TradeUpResult]:
        """Load search results from file."""
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        return [TradeUpResult(**result_data) for result_data in data['results']]


def format_search_results(results: List[TradeUpResult], top_n: int = 10) -> str:
    """Format search results for display."""
    if not results:
        return "No profitable trade-ups found."
    
    output = []
    output.append("=" * 80)
    output.append(f"         TOP {min(top_n, len(results))} PROFITABLE TRADE-UPS")
    output.append("=" * 80)
    
    for i, result in enumerate(results[:top_n], 1):
        output.append(f"\n#{i} - {result.profit_percentage:.1f}% Profit")
        output.append("-" * 40)
        output.append(f"Input Cost: ${result.input_cost:.2f}")
        output.append(f"Expected Value: ${result.expected_value:.2f}")
        output.append(f"Expected Profit: ${result.expected_profit:.2f}")
        output.append(f"Risk Score: {result.risk_score:.1%} chance of loss")
        output.append(f"Collections: {', '.join(result.collections_used)}")
        output.append(f"Possible Outcomes: {result.num_outcomes}")
        
        output.append("\nInput Skins:")
        skin_counts = {}
        for skin_data in result.input_skins:
            skin_name = skin_data['name']
            if skin_name in skin_counts:
                skin_counts[skin_name] += 1
            else:
                skin_counts[skin_name] = 1
        
        for skin_name, count in skin_counts.items():
            count_str = f" x{count}" if count > 1 else ""
            skin_price = next(s['price'] for s in result.input_skins if s['name'] == skin_name)
            output.append(f"  {skin_name}{count_str} - ${skin_price:.2f}")
        
        output.append(f"\nBest Case: +${result.best_case_profit:.2f}")
        output.append(f"Worst Case: -${result.worst_case_loss:.2f}")
    
    output.append("\n" + "=" * 80)
    output.append(f"Total profitable combinations found: {len(results)}")
    
    return "\n".join(output)
