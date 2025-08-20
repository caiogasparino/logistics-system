import time
import random
from models import Vehicle, Location, Order, Arc
from policies import IntelligentPolicy, RandomPolicy
from simulator import Simulator
from scenarios import create_simple_scenario, create_medium_scenario, create_large_scenario


def quick_demo():
    print("QUICK DEMO")
    print("=" * 40)
    
    locations, orders, vehicles, arcs = create_simple_scenario()
    
    print(f"Locations: {len(locations)}")
    print(f"Orders: {len(orders)}")
    print(f"Vehicles: {len(vehicles)}")
    
    policy = IntelligentPolicy()
    simulator = Simulator(locations, orders, vehicles, arcs, policy)
    
    results = simulator.run(max_time=200)
    
    print(f"\nRESULTS:")
    print(f"Success rate: {results.on_time_rate:.1%}")
    print(f"Average delay: {results.average_delay:.1f} min")
    print(f"Total distance: {results.total_distance}")


def comparison_demo():
    print("POLICY COMPARISON")
    print("=" * 50)
    
    locations, orders, vehicles, arcs = create_medium_scenario()
    
    policies = [
        ("Random", RandomPolicy()),
        ("Intelligent", IntelligentPolicy())
    ]
    
    results = {}
    
    for policy_name, policy in policies:
        print(f"\n{policy_name} Policy:")
        print("-" * 20)
        
        fresh_vehicles = [Vehicle(v.id, v.capacity, v.current_location_id) for v in vehicles]
        
        simulator = Simulator(locations, orders, fresh_vehicles, arcs, policy)
        result = simulator.run(max_time=400)
        
        results[policy_name] = result
        
        print(f"On-time deliveries: {result.served_on_time}/{result.total_orders}")
        print(f"Success rate: {result.on_time_rate:.1%}")
        print(f"Average delay: {result.average_delay:.1f} min")
        print(f"Distance: {result.total_distance}")
    
    print(f"\nFINAL COMPARISON:")
    print("=" * 30)
    
    intelligent_result = results["Intelligent"]
    random_result = results["Random"]
    
    improvement_rate = ((intelligent_result.on_time_rate - random_result.on_time_rate) / 
                       random_result.on_time_rate * 100) if random_result.on_time_rate > 0 else 0
    
    distance_reduction = ((random_result.total_distance - intelligent_result.total_distance) / 
                         random_result.total_distance * 100) if random_result.total_distance > 0 else 0
    
    print(f"Success rate improvement: {improvement_rate:+.1f}%")
    print(f"Distance reduction: {distance_reduction:+.1f}%")


def stress_test():
    print("\nSTRESS TEST")
    print("=" * 30)
    print("This test may take a few minutes...")
    
    locations, orders, vehicles, arcs = create_large_scenario()
    
    print(f"Scenario: {len(orders)} orders, {len(vehicles)} vehicles, {len(locations)} locations")
    
    start_time = time.time()
    
    policy = IntelligentPolicy()
    simulator = Simulator(locations, orders, vehicles, arcs, policy)
    results = simulator.run(max_time=720)
    
    end_time = time.time()
    execution_time = end_time - start_time
    
    print(f"\nSTRESS TEST RESULTS:")
    print(f"Success rate: {results.on_time_rate:.1%}")
    print(f"Average delay: {results.average_delay:.1f} min")
    print(f"Total distance: {results.total_distance}")
    print(f"Execution time: {execution_time:.2f} seconds")
    print(f"Performance: {len(orders)/execution_time:.1f} orders/second")