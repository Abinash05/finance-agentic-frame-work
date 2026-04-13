"""
Example: Using the Trading Agent Framework from Python
"""

from trading_agent import TradingAgent

def example_basic():
    """Example 1: Run a single backtest simulation."""
    print("=" * 50)
    print("Example 1: Single Simulation")
    print("=" * 50)
    
    agent = TradingAgent()
    results = agent.run_simulation(seed=42, agent_id=1)
    agent.print_results(results)


def example_multiple():
    """Example 2: Run multiple simulations with different seeds."""
    print("\n" + "=" * 50)
    print("Example 2: Multiple Simulations")
    print("=" * 50)
    
    agent = TradingAgent()
    results = agent.run_multiple_simulations(num_simulations=5, base_seed=42)
    
    print(f"\nRunning {len(results)} simulations...\n")
    
    total_value = 0
    for i, result in enumerate(results, 1):
        print(f"Simulation {i}:")
        print(f"  Balance: ${result['balance']:>10.2f}")
        print(f"  Holdings: {result['holdings']:>9} shares")
        print(f"  Final Price: ${result['final_price']:>7.2f}")
        print(f"  Total Value: ${result['total_value']:>8.2f}")
        total_value += result['total_value']
    
    print(f"\nAverage Total Value: ${total_value / len(results):.2f}")


def example_analysis():
    """Example 3: Analyze results programmatically."""
    print("\n" + "=" * 50)
    print("Example 3: Analysis")
    print("=" * 50)
    
    agent = TradingAgent()
    results = agent.run_multiple_simulations(num_simulations=10, base_seed=100)
    
    values = [r['total_value'] for r in results]
    
    print(f"\nStatistics from {len(results)} simulations:")
    print(f"  Max Value:     ${max(values):.2f}")
    print(f"  Min Value:     ${min(values):.2f}")
    print(f"  Avg Value:     ${sum(values) / len(values):.2f}")
    
    initial_value = 100000.00
    profitable = sum(1 for v in values if v > initial_value)
    print(f"  Profitable:    {profitable}/{len(results)} ({100*profitable/len(results):.1f}%)")


if __name__ == "__main__":
    example_basic()
    example_multiple()
    example_analysis()
