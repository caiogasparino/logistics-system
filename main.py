#!/usr/bin/env python3

import sys
import random
from models import Location, Order, Vehicle
from scenarios import create_simple_scenario
from policies import IntelligentPolicy
from simulator import Simulator
from utils import quick_demo, comparison_demo, stress_test, run_comparison


def interactive_menu():
    print("LOGISTICS ROUTING SYSTEM")
    print("=" * 50)
    print()
    print("Choose an option:")
    print("1. Quick demo (30s)")
    print("2. Policy comparison (2min)")
    print("3. Custom scenario")
    print("4. Stress test")
    print("0. Exit")
    print()
    
    while True:
        try:
            choice = input("Enter your option (0-4): ").strip()
            
            if choice == "0":
                print("Goodbye!")
                break
            elif choice == "1":
                quick_demo()
                break
            elif choice == "2":
                comparison_demo()
                break
            elif choice == "3":
                custom_scenario()
                break
            elif choice == "4":
                stress_test()
                break
            else:
                print("Invalid option! Enter 0-4")
        except KeyboardInterrupt:
            print("\nInterrupted by user!")
            break
        except Exception as e:
            print(f"Error: {e}")


def custom_scenario():
    print("\nCUSTOM SCENARIO")
    print("=" * 30)
    
    try:
        num_orders = int(input("Number of orders (3-20): ") or "5")
        num_vehicles = int(input("Number of vehicles (1-5): ") or "2")
        max_time = int(input("Max time in minutes (60-600): ") or "240")
        
        num_orders = max(3, min(20, num_orders))
        num_vehicles = max(1, min(5, num_vehicles))
        max_time = max(60, min(600, max_time))
        
        print(f"\nCreating scenario: {num_orders} orders, {num_vehicles} vehicles, {max_time}min")
        
        locations = [Location(i, f"Location_{i}") for i in range(1, 8)]
        
        orders = []
        for i in range(1, num_orders + 1):
            origin = random.randint(1, 3)
            destination = random.randint(4, 7)
            deadline = random.randint(60, max_time - 60)
            quantity = random.randint(3, 15)
            orders.append(Order(i, origin, destination, deadline, quantity))
        
        vehicles = []
        for i in range(1, num_vehicles + 1):
            capacity = random.randint(15, 30)
            location = random.randint(1, 3)
            vehicles.append(Vehicle(i, capacity, location))
        
        arcs = []
        for i in range(1, 8):
            for j in range(1, 8):
                if i != j:
                    time = abs(i - j) * 20 + random.randint(5, 25)
                    from models import Arc
                    arcs.append(Arc(i, j, time))
        
        policy = IntelligentPolicy()
        simulator = Simulator(locations, orders, vehicles, arcs, policy)
        results = simulator.run(max_time=max_time)
        
        print(f"\nRESULTS:")
        print(f"Success rate: {results.on_time_rate:.1%}")
        print(f"Average delay: {results.average_delay:.1f} min")
        print(f"Total distance: {results.total_distance}")
        
    except ValueError:
        print("Invalid values! Using defaults.")
        quick_demo()


def main():
    print("Starting Logistics Routing System...")
    
    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()
        
        if mode == "quick":
            quick_demo()
        elif mode == "compare":
            comparison_demo()
        elif mode == "stress":
            stress_test()
        elif mode == "full":
            run_comparison()
        elif mode == "help":
            print("\nEXECUTION MODES:")
            print("python main.py quick    - Quick demo")
            print("python main.py compare  - Policy comparison")
            print("python main.py stress   - Stress test")
            print("python main.py full     - Full comparison")
            print("python main.py          - Interactive menu")
        else:
            print(f"Mode '{mode}' not recognized. Use 'help' for options.")
    else:
        interactive_menu()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nSystem terminated by user!")
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        print("Try running with: python main.py help")
    
    print("\nThank you for using the system!")