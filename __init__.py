"""
Trading Agent Framework v0.1.0

A high-performance Python framework for backtesting trading agents powered by C.

Usage:
    from trading_agent import TradingAgent
    
    agent = TradingAgent()
    results = agent.run_simulation(seed=42)
    print(f"Final Value: ${results['total_value']:.2f}")
"""

from trading_agent import TradingAgent

__version__ = "0.1.0"
__all__ = ["TradingAgent"]
