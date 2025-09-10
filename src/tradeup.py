"""
Core trade-up calculation logic for CS2 Trade-Up Bot.

This module contains the essential functions for calculating CS2 trade-up outcomes,
including float calculations, possible outcomes determination, and Expected Value (EV) calculations.
"""

import statistics
from typing import List, Dict, Tuple
from dataclasses import dataclass


@dataclass
class Skin:
    """Represents a CS2 skin with its properties."""
    name: str
    collection: str
    rarity: str
    min_float: float
    max_float: float
    price: float = 0.0
    float_value: float = 0.0


@dataclass
class TradeUpOutcome:
    """Represents a possible outcome from a trade-up."""
    skin: Skin
    probability: float
    output_float: float


def calculate_output_float(input_floats: List[float]) -> float:
    """
    Calculate the output float value for a trade-up.
    
    CS2 trade-up formula: Output float = average of input floats + random factor
    For simplicity, we'll use the average (the random factor averages to 0).
    
    Args:
        input_floats: List of float values from the 10 input skins
        
    Returns:
        The calculated output float value
    """
    if len(input_floats) != 10:
        raise ValueError("Trade-up requires exactly 10 input skins")
    
    if not all(0.0 <= f <= 1.0 for f in input_floats):
        raise ValueError("All float values must be between 0.0 and 1.0")
    
    return statistics.mean(input_floats)


def get_rarity_upgrade(current_rarity: str) -> str:
    """
    Get the next rarity level for trade-up.
    
    Args:
        current_rarity: Current rarity level
        
    Returns:
        Next rarity level
    """
    rarity_order = [
        "Consumer Grade",
        "Industrial Grade", 
        "Mil-Spec",
        "Restricted",
        "Classified",
        "Covert"
    ]
    
    try:
        current_index = rarity_order.index(current_rarity)
        if current_index >= len(rarity_order) - 1:
            raise ValueError(f"Cannot upgrade beyond {current_rarity}")
        return rarity_order[current_index + 1]
    except ValueError:
        raise ValueError(f"Unknown rarity: {current_rarity}")


def get_possible_outcomes(input_skins: List[Skin], skin_database: List[Skin]) -> List[TradeUpOutcome]:
    """
    Determine all possible outcomes from a trade-up.
    
    Args:
        input_skins: List of 10 input skins for the trade-up
        skin_database: Database of all available skins
        
    Returns:
        List of possible outcomes with their probabilities
    """
    if len(input_skins) != 10:
        raise ValueError("Trade-up requires exactly 10 input skins")
    
    # Verify all input skins are the same rarity
    rarities = set(skin.rarity for skin in input_skins)
    if len(rarities) != 1:
        raise ValueError("All input skins must be the same rarity")
    
    input_rarity = rarities.pop()
    output_rarity = get_rarity_upgrade(input_rarity)
    
    # Get all collections from input skins
    input_collections = set(skin.collection for skin in input_skins)
    
    # Find all possible output skins (next rarity from same collections)
    possible_outputs = [
        skin for skin in skin_database
        if skin.rarity == output_rarity and skin.collection in input_collections
    ]
    
    if not possible_outputs:
        raise ValueError(f"No possible outputs found for collections: {input_collections}")
    
    # Calculate probabilities based on collection distribution
    collection_counts = {}
    for skin in input_skins:
        collection_counts[skin.collection] = collection_counts.get(skin.collection, 0) + 1
    
    outcomes = []
    for output_skin in possible_outputs:
        # Probability = (number of skins from this collection / 10) / (number of possible outputs from this collection)
        collection_input_count = collection_counts.get(output_skin.collection, 0)
        collection_output_count = len([s for s in possible_outputs if s.collection == output_skin.collection])
        
        if collection_input_count > 0:
            probability = (collection_input_count / 10) / collection_output_count
            
            # Calculate output float (average of inputs, clamped to output skin's range)
            avg_float = calculate_output_float([skin.float_value for skin in input_skins])
            output_float = max(output_skin.min_float, min(output_skin.max_float, avg_float))
            
            outcomes.append(TradeUpOutcome(
                skin=output_skin,
                probability=probability,
                output_float=output_float
            ))
    
    return outcomes


def calculate_ev(outcomes: List[TradeUpOutcome], steam_fee: float = 0.13) -> Dict[str, float]:
    """
    Calculate the Expected Value (EV) of a trade-up.
    
    Args:
        outcomes: List of possible outcomes with probabilities
        steam_fee: Steam marketplace fee (default 13%)
        
    Returns:
        Dictionary containing EV calculations
    """
    if not outcomes:
        raise ValueError("No outcomes provided for EV calculation")
    
    # Verify probabilities sum to 1 (approximately)
    total_probability = sum(outcome.probability for outcome in outcomes)
    if abs(total_probability - 1.0) > 0.01:
        raise ValueError(f"Probabilities must sum to 1.0, got {total_probability}")
    
    # Calculate expected value
    expected_value = sum(
        outcome.probability * outcome.skin.price * (1 - steam_fee)
        for outcome in outcomes
    )
    
    # Calculate additional statistics
    max_value = max(outcome.skin.price for outcome in outcomes) * (1 - steam_fee)
    min_value = min(outcome.skin.price for outcome in outcomes) * (1 - steam_fee)
    
    # Calculate weighted average price
    avg_value = sum(outcome.probability * outcome.skin.price for outcome in outcomes)
    
    return {
        "expected_value": expected_value,
        "max_possible_value": max_value,
        "min_possible_value": min_value,
        "average_outcome_value": avg_value,
        "steam_fee": steam_fee
    }


def analyze_tradeup_profitability(input_skins: List[Skin], outcomes: List[TradeUpOutcome], 
                                steam_fee: float = 0.13) -> Dict[str, any]:
    """
    Perform a complete analysis of a trade-up's profitability.
    
    Args:
        input_skins: List of input skins
        outcomes: List of possible outcomes
        steam_fee: Steam marketplace fee
        
    Returns:
        Complete analysis including costs, EV, and profitability
    """
    # Calculate input cost
    input_cost = sum(skin.price for skin in input_skins)
    
    # Calculate EV
    ev_data = calculate_ev(outcomes, steam_fee)
    expected_value = ev_data["expected_value"]
    
    # Calculate profit/loss
    expected_profit = expected_value - input_cost
    profit_percentage = (expected_profit / input_cost) * 100 if input_cost > 0 else 0
    
    # Determine if profitable
    is_profitable = expected_profit > 0
    
    return {
        "input_cost": input_cost,
        "expected_value": expected_value,
        "expected_profit": expected_profit,
        "profit_percentage": profit_percentage,
        "is_profitable": is_profitable,
        "outcomes": outcomes,
        "ev_details": ev_data,
        "num_outcomes": len(outcomes),
        "best_case": max(outcomes, key=lambda x: x.skin.price),
        "worst_case": min(outcomes, key=lambda x: x.skin.price)
    }
