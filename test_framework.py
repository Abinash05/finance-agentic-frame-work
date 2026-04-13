#!/usr/bin/env python3
"""Quick test to verify the framework works"""

from trading_agent import TradingAgent

print("=" * 50)
print("Testing Trading Agent Framework")
print("=" * 50)

agent = TradingAgent()
print("✓ Framework successfully imported!")

results = agent.run_simulation(seed=99, agent_id=1)
print(f"✓ Simulation ran successfully!")
print(f"  Total Value: ${results['total_value']:.2f}")
print(f"  Balance: ${results['balance']:.2f}")
print(f"  Holdings: {results['holdings']} shares")

print("\n✓ Framework is ready to use!")
print("\nExample usage:")
print("  from trading_agent import TradingAgent")
print("  agent = TradingAgent()")
print("  results = agent.run_simulation(seed=42)")
