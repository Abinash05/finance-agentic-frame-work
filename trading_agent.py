"""
Trading Agent Framework - Python wrapper for C-based trading simulator
"""

import ctypes
import os
from pathlib import Path

# Get the directory where this module is located
MODULE_DIR = Path(__file__).parent

# Try to find the compiled library
def _find_library():
    """Find the compiled C library (.dll on Windows)"""
    dll_names = ['app.dll', 'libapp.so', 'libapp.dylib']
    
    for dll_name in dll_names:
        dll_path = MODULE_DIR / dll_name
        if dll_path.exists():
            return str(dll_path)
    
    # If not found, raise error
    raise FileNotFoundError(
        f"Could not find compiled library. Expected one of {dll_names} in {MODULE_DIR}\n"
        "Please run: python build_library.py"
    )

# Load the C library
_lib = ctypes.CDLL(_find_library())

# Define the BacktestResult structure
class BacktestResult(ctypes.Structure):
    _fields_ = [
        ("balance", ctypes.c_double),
        ("holdings", ctypes.c_int),
        ("final_price", ctypes.c_double),
        ("total_value", ctypes.c_double),
    ]

# Define function signatures
_lib.run_backtest.argtypes = [ctypes.c_int, ctypes.c_int]
_lib.run_backtest.restype = ctypes.POINTER(BacktestResult)

_lib.free_result.argtypes = [ctypes.POINTER(BacktestResult)]
_lib.free_result.restype = None


class TradingAgent:
    """
    Python wrapper for the C-based trading agent simulator.
    
    This class provides a high-level interface to run backtests
    of a moving average trading strategy.
    """
    
    def __init__(self):
        """Initialize the trading agent framework."""
        pass
    
    @staticmethod
    def run_simulation(seed=42, agent_id=1):
        """
        Run a single backtest simulation.
        
        Args:
            seed (int): Random seed for reproducibility (default: 42)
            agent_id (int): ID of the agent (default: 1)
        
        Returns:
            dict: Results containing:
                - balance: Final cash balance in dollars
                - holdings: Number of shares held
                - final_price: Final market price
                - total_value: Total portfolio value (cash + holdings value)
        
        Example:
            >>> agent = TradingAgent()
            >>> results = agent.run_simulation(seed=42, agent_id=1)
            >>> print(f"Final balance: ${results['total_value']:.2f}")
        """
        result_ptr = _lib.run_backtest(seed, agent_id)
        result = result_ptr.contents
        
        results = {
            'balance': result.balance,
            'holdings': result.holdings,
            'final_price': result.final_price,
            'total_value': result.total_value,
        }
        
        _lib.free_result(result_ptr)
        
        return results
    
    @staticmethod
    def run_multiple_simulations(num_simulations=10, base_seed=42):
        """
        Run multiple simulations with different seeds.
        
        Args:
            num_simulations (int): Number of simulations to run
            base_seed (int): Starting seed value
        
        Returns:
            list: List of result dictionaries
        
        Example:
            >>> agent = TradingAgent()
            >>> results = agent.run_multiple_simulations(num_simulations=5)
            >>> for i, r in enumerate(results):
            ...     print(f"Sim {i+1}: ${r['total_value']:.2f}")
        """
        results = []
        for i in range(num_simulations):
            seed = base_seed + i
            result = TradingAgent.run_simulation(seed=seed, agent_id=i+1)
            results.append(result)
        
        return results
    
    @staticmethod
    def print_results(results):
        """
        Pretty print backtest results.
        
        Args:
            results (dict): Result dictionary from run_simulation
        """
        print("\n===== BACKTEST RESULTS =====")
        print(f"Balance:     ${results['balance']:.2f}")
        print(f"Holdings:    {results['holdings']} shares")
        print(f"Final Price: ${results['final_price']:.2f}")
        print(f"Total Value: ${results['total_value']:.2f}")


if __name__ == "__main__":
    # Example usage
    agent = TradingAgent()
    results = agent.run_simulation()
    agent.print_results(results)
