# Logistics Routing System

An intelligent logistics routing system that optimizes delivery routes using multiple routing policies and simulation-based evaluation.

## Features

- **Multiple Routing Policies**
  - Random Policy: Baseline random routing
  - Intelligent Policy: Heuristic-based optimization using Floyd-Warshall algorithm
  - Advanced Policy: Machine learning-enhanced routing with adaptive learning

- **Realistic Simulation Engine**
  - Vehicle capacity management
  - Time-based delivery deadlines
  - Multi-location network support
  - Performance metrics tracking

- **Flexible Scenarios**
  - Pre-configured test scenarios (simple, medium, large)
  - Custom scenario generation
  - Stress testing capabilities

## Installation

```bash
git clone https://github.com/yourusername/logistics-system.git
cd logistics-system
pip install -r requirements.txt
```

## Usage

### Interactive Menu
```bash
python main.py
```

### Command Line Options
```bash
python main.py quick    # Quick demonstration (30 seconds)
python main.py compare  # Policy comparison (2 minutes)
python main.py stress   # Stress test with large scenario
python main.py full     # Full comparison of all policies
python main.py help     # Show available options
```

## Project Structure

```
logistics-system/
├── main.py                 # Entry point with CLI interface
├── models/                 # Data models
│   ├── location.py        # Distribution centers and customers
│   ├── order.py           # Delivery orders
│   ├── vehicle.py         # Fleet vehicles
│   └── arc.py             # Network connections
├── policies/              # Routing algorithms
│   ├── base.py            # Abstract policy interface
│   ├── random_policy.py   # Random routing baseline
│   ├── intelligent_policy.py  # Heuristic optimization
│   └── advanced_policy.py # ML-enhanced routing
├── simulator/             # Simulation engine
│   ├── simulator.py       # Core simulation logic
│   └── results.py         # Results data structure
├── scenarios/             # Test scenarios
│   ├── sample_scenarios.py    # Default scenarios
│   └── test_scenarios.py      # Various test cases
├── utils/                 # Utilities
│   ├── comparison.py      # Policy comparison tools
│   └── demo.py            # Demo functions
└── requirements.txt       # Python dependencies
```

## Key Metrics

The system evaluates routing policies based on:
- **On-time delivery rate**: Percentage of orders delivered before deadline
- **Average delay**: Average minutes late for delayed deliveries
- **Total distance traveled**: Sum of all vehicle distances
- **Fleet utilization**: Efficiency of vehicle capacity usage

## Algorithm Details

### Intelligent Policy
- Uses Floyd-Warshall algorithm for shortest path calculation
- Prioritizes orders by urgency (deadline proximity)
- Considers vehicle capacity constraints
- Implements strategic positioning during idle time

### Advanced Policy
- Builds on Intelligent Policy foundation
- Adds exploration/exploitation balance
- Learns from historical performance
- Adapts routing decisions over time

## Performance

Typical improvements of Intelligent Policy over Random baseline:
- 40-60% increase in on-time delivery rate
- 30-50% reduction in average delays
- 20-30% reduction in total distance traveled

## Requirements

- Python 3.8+
- See `requirements.txt` for package dependencies

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss proposed changes.

## License

[MIT](LICENSE)