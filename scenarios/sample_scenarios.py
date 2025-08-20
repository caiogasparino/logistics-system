from typing import Tuple, List
from models import Location, Order, Vehicle, Arc


def create_sample_scenario() -> Tuple[List[Location], List[Order], List[Vehicle], List[Arc]]:
    locations = [
        Location(1, "Centro de Distribuição A"),
        Location(2, "Centro de Distribuição B"), 
        Location(3, "Cliente Norte"),
        Location(4, "Cliente Sul"),
        Location(5, "Cliente Leste"),
        Location(6, "Cliente Oeste")
    ]
    
    orders = [
        Order(1, 1, 3, 120, 5),
        Order(2, 1, 4, 180, 8),
        Order(3, 2, 5, 150, 6),
        Order(4, 2, 6, 200, 4),
        Order(5, 1, 5, 100, 10),
        Order(6, 2, 3, 160, 7),
    ]
    
    vehicles = [
        Vehicle(1, 15, 1),
        Vehicle(2, 20, 2),
        Vehicle(3, 12, 1),
    ]
    
    arcs = []
    travel_times = {
        (1, 2): 30, (2, 1): 30,
        (1, 3): 45, (3, 1): 45,
        (1, 4): 60, (4, 1): 60,
        (1, 5): 50, (5, 1): 50,
        (1, 6): 70, (6, 1): 70,
        (2, 3): 55, (3, 2): 55,
        (2, 4): 40, (4, 2): 40,
        (2, 5): 35, (5, 2): 35,
        (2, 6): 45, (6, 2): 45,
        (3, 4): 90, (4, 3): 90,
        (3, 5): 65, (5, 3): 65,
        (3, 6): 85, (6, 3): 85,
        (4, 5): 75, (5, 4): 75,
        (4, 6): 55, (6, 4): 55,
        (5, 6): 80, (6, 5): 80,
    }
    
    for (origin, dest), time in travel_times.items():
        arcs.append(Arc(origin, dest, time))
    
    return locations, orders, vehicles, arcs