from typing import Dict
from models import Vehicle
from policies import RandomPolicy, IntelligentPolicy, AdvancedPolicy
from simulator import Simulator
from scenarios import create_sample_scenario


def run_comparison():
    locations, orders, vehicles, arcs = create_sample_scenario()
    
    policies = [
        RandomPolicy(),
        IntelligentPolicy(),
        AdvancedPolicy()
    ]
    
    results = {}
    
    for policy in policies:
        print(f"\n{'='*50}")
        print(f"Testing {policy.name} Policy")
        print(f"{'='*50}")
        
        fresh_vehicles = [Vehicle(v.id, v.capacity, v.current_location_id) for v in vehicles]
        
        simulator = Simulator(locations, orders, fresh_vehicles, arcs, policy)
        result = simulator.run()
        results[policy.name] = result
        
        print(result)
    
    print(f"\n{'='*50}")
    print("COMPARISON SUMMARY")
    print(f"{'='*50}")
    
    for policy_name, result in results.items():
        print(f"{policy_name:15} | On-time: {result.on_time_rate:6.1%} | "
              f"Avg Delay: {result.average_delay:5.1f}m | "
              f"Distance: {result.total_distance:4d}")