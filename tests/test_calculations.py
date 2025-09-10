"""
Unit tests for the core trade-up calculation logic.
"""

import sys
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import pytest
from src.tradeup import (
    Skin, TradeUpOutcome, calculate_output_float, get_rarity_upgrade,
    get_possible_outcomes, calculate_ev, analyze_tradeup_profitability
)


class TestCalculateOutputFloat:
    """Tests for calculate_output_float function."""
    
    def test_valid_floats(self):
        """Test with valid float values."""
        input_floats = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
        result = calculate_output_float(input_floats)
        expected = sum(input_floats) / len(input_floats)
        assert abs(result - expected) < 0.0001
    
    def test_all_same_floats(self):
        """Test with all identical float values."""
        input_floats = [0.5] * 10
        result = calculate_output_float(input_floats)
        assert result == 0.5
    
    def test_edge_case_floats(self):
        """Test with edge case float values."""
        input_floats = [0.0] * 5 + [1.0] * 5
        result = calculate_output_float(input_floats)
        assert result == 0.5
    
    def test_wrong_number_of_floats(self):
        """Test with wrong number of input floats."""
        with pytest.raises(ValueError, match="Trade-up requires exactly 10 input skins"):
            calculate_output_float([0.1, 0.2, 0.3])
    
    def test_invalid_float_values(self):
        """Test with invalid float values."""
        with pytest.raises(ValueError, match="All float values must be between 0.0 and 1.0"):
            calculate_output_float([0.1] * 9 + [1.5])


class TestGetRarityUpgrade:
    """Tests for get_rarity_upgrade function."""
    
    def test_valid_rarity_upgrades(self):
        """Test valid rarity upgrades."""
        assert get_rarity_upgrade("Consumer Grade") == "Industrial Grade"
        assert get_rarity_upgrade("Industrial Grade") == "Mil-Spec"
        assert get_rarity_upgrade("Mil-Spec") == "Restricted"
        assert get_rarity_upgrade("Restricted") == "Classified"
        assert get_rarity_upgrade("Classified") == "Covert"
    
    def test_invalid_rarity(self):
        """Test with invalid rarity."""
        with pytest.raises(ValueError, match="Unknown rarity"):
            get_rarity_upgrade("Invalid Rarity")
    
    def test_max_rarity(self):
        """Test upgrading from max rarity."""
        with pytest.raises(ValueError, match="Cannot upgrade beyond Covert"):
            get_rarity_upgrade("Covert")


class TestGetPossibleOutcomes:
    """Tests for get_possible_outcomes function."""
    
    def setup_method(self):
        """Set up test data."""
        # Create test skins
        self.input_skins = [
            Skin("AK-47 | Test1", "Collection A", "Mil-Spec", 0.0, 1.0, 10.0, 0.15),
            Skin("AK-47 | Test2", "Collection A", "Mil-Spec", 0.0, 1.0, 10.0, 0.25),
            Skin("AK-47 | Test3", "Collection A", "Mil-Spec", 0.0, 1.0, 10.0, 0.35),
            Skin("AK-47 | Test4", "Collection B", "Mil-Spec", 0.0, 1.0, 10.0, 0.45),
            Skin("AK-47 | Test5", "Collection B", "Mil-Spec", 0.0, 1.0, 10.0, 0.55),
            Skin("AK-47 | Test6", "Collection B", "Mil-Spec", 0.0, 1.0, 10.0, 0.65),
            Skin("AK-47 | Test7", "Collection B", "Mil-Spec", 0.0, 1.0, 10.0, 0.75),
            Skin("AK-47 | Test8", "Collection B", "Mil-Spec", 0.0, 1.0, 10.0, 0.85),
            Skin("AK-47 | Test9", "Collection B", "Mil-Spec", 0.0, 1.0, 10.0, 0.95),
            Skin("AK-47 | Test10", "Collection A", "Mil-Spec", 0.0, 1.0, 10.0, 0.05),
        ]
        
        self.skin_database = [
            # Input skins (Mil-Spec)
            *self.input_skins,
            # Possible outcomes (Restricted)
            Skin("M4A4 | Output1", "Collection A", "Restricted", 0.0, 1.0, 25.0),
            Skin("M4A4 | Output2", "Collection A", "Restricted", 0.0, 1.0, 30.0),
            Skin("AWP | Output1", "Collection B", "Restricted", 0.0, 1.0, 50.0),
        ]
    
    def test_valid_outcomes(self):
        """Test getting valid outcomes."""
        outcomes = get_possible_outcomes(self.input_skins, self.skin_database)
        
        assert len(outcomes) == 3  # 2 from Collection A, 1 from Collection B
        
        # Check probabilities sum to 1
        total_prob = sum(outcome.probability for outcome in outcomes)
        assert abs(total_prob - 1.0) < 0.01
    
    def test_wrong_number_of_inputs(self):
        """Test with wrong number of input skins."""
        with pytest.raises(ValueError, match="Trade-up requires exactly 10 input skins"):
            get_possible_outcomes(self.input_skins[:5], self.skin_database)
    
    def test_mixed_rarities(self):
        """Test with mixed rarity input skins."""
        mixed_skins = self.input_skins.copy()
        mixed_skins[0] = Skin("Different", "Collection A", "Restricted", 0.0, 1.0, 10.0, 0.15)
        
        with pytest.raises(ValueError, match="All input skins must be the same rarity"):
            get_possible_outcomes(mixed_skins, self.skin_database)


class TestCalculateEV:
    """Tests for calculate_ev function."""
    
    def setup_method(self):
        """Set up test data."""
        self.outcomes = [
            TradeUpOutcome(
                Skin("Skin1", "Collection A", "Restricted", 0.0, 1.0, 20.0),
                0.5, 0.2
            ),
            TradeUpOutcome(
                Skin("Skin2", "Collection A", "Restricted", 0.0, 1.0, 40.0),
                0.3, 0.3
            ),
            TradeUpOutcome(
                Skin("Skin3", "Collection A", "Restricted", 0.0, 1.0, 60.0),
                0.2, 0.4
            ),
        ]
    
    def test_valid_ev_calculation(self):
        """Test valid EV calculation."""
        result = calculate_ev(self.outcomes, steam_fee=0.13)
        
        # Expected value = (20*0.5 + 40*0.3 + 60*0.2) * 0.87 = 36 * 0.87 = 31.32
        expected_ev = (20 * 0.5 + 40 * 0.3 + 60 * 0.2) * 0.87
        
        assert abs(result["expected_value"] - expected_ev) < 0.01
        assert result["max_possible_value"] == 60 * 0.87
        assert result["min_possible_value"] == 20 * 0.87
        assert result["steam_fee"] == 0.13
    
    def test_empty_outcomes(self):
        """Test with empty outcomes list."""
        with pytest.raises(ValueError, match="No outcomes provided"):
            calculate_ev([])
    
    def test_invalid_probabilities(self):
        """Test with probabilities that don't sum to 1."""
        invalid_outcomes = [
            TradeUpOutcome(
                Skin("Skin1", "Collection A", "Restricted", 0.0, 1.0, 20.0),
                0.8, 0.2  # Probabilities sum to more than 1
            ),
            TradeUpOutcome(
                Skin("Skin2", "Collection A", "Restricted", 0.0, 1.0, 40.0),
                0.8, 0.3
            ),
        ]
        
        with pytest.raises(ValueError, match="Probabilities must sum to 1.0"):
            calculate_ev(invalid_outcomes)


class TestAnalyzeTradeupProfitability:
    """Tests for analyze_tradeup_profitability function."""
    
    def setup_method(self):
        """Set up test data."""
        self.input_skins = [
            Skin("Input", "Collection A", "Mil-Spec", 0.0, 1.0, 5.0, 0.15)
            for _ in range(10)
        ]
        
        self.outcomes = [
            TradeUpOutcome(
                Skin("Output1", "Collection A", "Restricted", 0.0, 1.0, 40.0),
                0.7, 0.2
            ),
            TradeUpOutcome(
                Skin("Output2", "Collection A", "Restricted", 0.0, 1.0, 80.0),
                0.3, 0.3
            ),
        ]
    
    def test_profitable_tradeup(self):
        """Test analysis of a profitable trade-up."""
        analysis = analyze_tradeup_profitability(self.input_skins, self.outcomes)
        
        input_cost = 10 * 5.0  # 50.0
        expected_value = (40 * 0.7 + 80 * 0.3) * 0.87  # 52 * 0.87 = 45.24
        expected_profit = expected_value - input_cost  # 45.24 - 50 = -4.76
        
        assert abs(analysis["input_cost"] - input_cost) < 0.01
        assert abs(analysis["expected_value"] - expected_value) < 0.01
        assert abs(analysis["expected_profit"] - expected_profit) < 0.01
        assert analysis["is_profitable"] == (expected_profit > 0)
        assert analysis["num_outcomes"] == 2
    
    def test_analysis_structure(self):
        """Test that analysis returns all required fields."""
        analysis = analyze_tradeup_profitability(self.input_skins, self.outcomes)
        
        required_fields = [
            "input_cost", "expected_value", "expected_profit", "profit_percentage",
            "is_profitable", "outcomes", "ev_details", "num_outcomes",
            "best_case", "worst_case"
        ]
        
        for field in required_fields:
            assert field in analysis


if __name__ == "__main__":
    pytest.main([__file__])
