# Trading Agent Framework

A high-performance Python framework for backtesting trading agents powered by C.

## Features

- **C Performance**: Core trading logic runs in optimized C code
- **Python Simplicity**: Easy-to-use Python API
- **Moving Average Strategy**: Pre-built dual moving average crossover strategy
- **Multiple Simulations**: Run multiple backtests with different random seeds
- **Cross-Platform**: Works on Windows, macOS, and Linux

## Installation & Setup

### 1. Build the C Library

First, compile the C code into a shared library:

```bash
python build_library.py
```

This creates:
- `app.dll` (Windows)
- `libapp.so` (Linux)
- `libapp.dylib` (macOS)

### 2. Import and Use

```python
from trading_agent import TradingAgent

agent = TradingAgent()
results = agent.run_simulation(seed=42, agent_id=1)
print(f"Final value: ${results['total_value']:.2f}")
```

## Quick Start

### Basic Example

```python
from trading_agent import TradingAgent

# Create an agent
agent = TradingAgent()

# Run a single simulation
results = agent.run_simulation(seed=42, agent_id=1)

# Print results
agent.print_results(results)
```

### Multiple Simulations

```python
from trading_agent import TradingAgent

agent = TradingAgent()

# Run 10 simulations
results = agent.run_multiple_simulations(num_simulations=10, base_seed=42)

# Analyze
for i, result in enumerate(results):
    print(f"Sim {i+1}: ${result['total_value']:.2f}")
```

See `example.py` for more examples.

## API Reference

### TradingAgent Class

#### `run_simulation(seed=42, agent_id=1)`

Run a single backtest simulation.

**Parameters:**
- `seed` (int): Random seed for reproducibility
- `agent_id` (int): ID of the agent

**Returns:** Dictionary with keys:
- `balance` (float): Final cash balance in dollars
- `holdings` (int): Number of shares held
- `final_price` (float): Final market price
- `total_value` (float): Total portfolio value

**Example:**
```python
results = agent.run_simulation(seed=42, agent_id=1)
```

#### `run_multiple_simulations(num_simulations=10, base_seed=42)`

Run multiple simulations with different seeds.

**Parameters:**
- `num_simulations` (int): Number of simulations
- `base_seed` (int): Starting seed value

**Returns:** List of result dictionaries

**Example:**
```python
results = agent.run_multiple_simulations(num_simulations=5)
```

#### `print_results(results)`

Pretty-print backtest results.

**Parameters:**
- `results` (dict): Result dictionary from `run_simulation`

**Example:**
```python
agent.print_results(results)
```

## Strategy Details

### Moving Average Crossover

The framework implements a simple dual moving average crossover strategy:

- **Short Window**: 5 days
- **Long Window**: 20 days
- **Buy Signal**: Short MA > Long MA (and sufficient balance)
- **Sell Signal**: Short MA < Long MA (and holdings available)

### Market

- **Market Data**: 200 steps of randomly generated prices (random walk)
- **Initial Balance**: $100,000
- **Fixed-Point Arithmetic**: Prices stored in cents for accuracy

## Project Structure

```
fince agentic framework/
├── app.c                 # Core C trading engine
├── trading_agent.py      # Python wrapper (ctypes-based)
├── build_library.py      # Build script to compile C code
├── example.py            # Usage examples
├── setup.py              # Python package setup
└── README.md             # This file
```

## How It Works

1. **C Core** (`app.c`):
   - Efficient market simulation
   - Fixed-point money calculations
   - Trading logic and strategy execution

2. **Python Wrapper** (`trading_agent.py`):
   - ctypes interface to C library
   - User-friendly API
   - Result structures and utilities

3. **Build System** (`build_library.py`):
   - Compiles C code to platform-specific library
   - Handles Windows, macOS, Linux differences

## Performance

The C-based implementation provides high performance for:
- Multiple simulations with different parameters
- Large-scale strategy backtesting
- Historical data analysis

## Requirements

- Python 3.6+
- GCC compiler (for building)
  - **Windows**: MinGW (https://www.mingw-w64.org/)
  - **macOS**: Xcode Command Line Tools (`xcode-select --install`)
  - **Linux**: gcc package (apt-get install gcc)

## Troubleshooting

### "ImportError: Could not find compiled library"

**Solution:** Run `python build_library.py` first.

### "gcc not found"

**Solution:** Install the appropriate compiler for your OS (see Requirements).

### Permission denied (macOS/Linux)

**Solution:** 
```bash
chmod +x build_library.py
python build_library.py
```

## Future Enhancements

- Support for multiple strategies
- Customizable parameters
- Real market data integration
- C extensions for more complex indicators
- Performance benchmarking tools

## License

MIT License

## Contributing

Contributions welcome! Please ensure:
- C code remains efficient
- Python API stays simple and clean
- Cross-platform compatibility

## Authors

Created as a flexible framework for backtesting trading agents.
