# Quick Start Guide - Trading Agent Framework

## 0. First Time Setup

```bash
# Build the C library (one-time)
python build_library.py
```

## 1. Basic Usage

```python
from trading_agent import TradingAgent

# Create an agent
agent = TradingAgent()

# Run a simulation
results = agent.run_simulation(seed=42, agent_id=1)

# Print results
print(f"Balance: ${results['balance']:.2f}")
print(f"Holdings: {results['holdings']}")
print(f"Final Price: ${results['final_price']:.2f}")
print(f"Total Value: ${results['total_value']:.2f}")
```

## 2. Running Multiple Tests

```python
from trading_agent import TradingAgent

agent = TradingAgent()

# Run 100 different simulations
results = agent.run_multiple_simulations(num_simulations=100, base_seed=42)

# Analyze results
values = [r['total_value'] for r in results]
print(f"Average: ${sum(values)/len(values):.2f}")
print(f"Max: ${max(values):.2f}")
print(f"Min: ${min(values):.2f}")
```

## 3. Working with Results

```python
from trading_agent import TradingAgent

agent = TradingAgent()
results = agent.run_simulation()

# Access individual fields
balance = results['balance']           # Cash on hand
holdings = results['holdings']         # Shares owned
final_price = results['final_price']   # Final market price
total = results['total_value']         # Total portfolio value
```

## 4. Strategy Understanding

The framework uses a **moving average crossover strategy**:

- Creates two moving averages (5-day and 20-day)
- **BUYS** when short MA crosses above long MA (if money available)
- **SELLS** when short MA crosses below long MA (if shares available)
- Starts with $100,000 to invest

## 5. Common Operations

```python
from trading_agent import TradingAgent

agent = TradingAgent()

# One-line run
result = agent.run_simulation(seed=123, agent_id=5)

# Pretty print
agent.print_results(result)

# Get profit/loss
initial = 100000
profit = result['total_value'] - initial
print(f"P&L: ${profit:.2f}")

# Loop through results
for i, r in enumerate(agent.run_multiple_simulations(5)):
    print(f"Run {i+1}: ${r['total_value']:.2f}")
```

## 6. Reproducibility

Use the same seed to get identical results:

```python
# These will produce the same results:
result1 = agent.run_simulation(seed=42)
result2 = agent.run_simulation(seed=42)
assert result1 == result2
```

## 7. Performance Testing

```python
import time
from trading_agent import TradingAgent

agent = TradingAgent()

# Time multiple simulations
start = time.time()
results = agent.run_multiple_simulations(num_simulations=1000)
elapsed = time.time() - start

print(f"1000 simulations in {elapsed:.2f} seconds")
print(f"Average per simulation: {elapsed/1000*1000:.2f}ms")
```

## 8. Parameter Exploration

```python
from trading_agent import TradingAgent

agent = TradingAgent()

# Test different seed ranges
for base_seed in [1, 100, 1000]:
    results = agent.run_multiple_simulations(
        num_simulations=50, 
        base_seed=base_seed
    )
    avg = sum(r['total_value'] for r in results) / len(results)
    print(f"Seed range {base_seed}: avg = ${avg:.2f}")
```

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `ImportError: Could not find compiled library` | Run `python build_library.py` |
| `ModuleNotFoundError: No module named 'ctypes'` | ctypes is built-in; reinstall Python |
| Slow performance | The C library is already optimized; consider batch processing |

## Next Steps

- Run `python example.py` to see more examples
- Check `README.md` for API reference
- Modify the C code in `app.c` to customize the strategy
- Rebuild with `python build_library.py` after any C code changes
