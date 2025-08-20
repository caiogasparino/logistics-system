import random
from typing import Tuple, List
from models import Location, Order, Vehicle, Arc


def create_simple_scenario() -> Tuple[List[Location], List[Order], List[Vehicle], List[Arc]]:
    locations = [
        Location(1, "Centro SP"),
        Location(2, "Centro RJ"),
        Location(3, "Cliente Zona Norte"),
        Location(4, "Cliente Zona Sul")
    ]
    
    orders = [
        Order(1, 1, 3, 90, 5),
        Order(2, 2, 4, 120, 8),
        Order(3, 1, 4, 150, 6),
    ]
    
    vehicles = [
        Vehicle(1, 20, 1),
        Vehicle(2, 15, 2),
    ]
    
    arcs = [
        Arc(1, 2, 45), Arc(2, 1, 45),
        Arc(1, 3, 30), Arc(3, 1, 30),
        Arc(1, 4, 60), Arc(4, 1, 60),
        Arc(2, 3, 50), Arc(3, 2, 50),
        Arc(2, 4, 35), Arc(4, 2, 35),
        Arc(3, 4, 40), Arc(4, 3, 40),
    ]
    
    return locations, orders, vehicles, arcs


def create_medium_scenario() -> Tuple[List[Location], List[Order], List[Vehicle], List[Arc]]:
    locations = [
        Location(1, "CD São Paulo"),
        Location(2, "CD Rio de Janeiro"),
        Location(3, "CD Belo Horizonte"),
        Location(4, "Cliente Campinas"),
        Location(5, "Cliente Niterói"),
        Location(6, "Cliente Contagem"),
        Location(7, "Cliente ABC Paulista"),
        Location(8, "Cliente Baixada Fluminense")
    ]
    
    orders = [
        Order(1, 1, 4, 120, 10),
        Order(2, 2, 5, 90, 7),
        Order(3, 3, 6, 150, 12),
        Order(4, 1, 7, 180, 8),
        Order(5, 2, 8, 200, 15),
        Order(6, 1, 5, 240, 6),
        Order(7, 3, 4, 300, 9),
        Order(8, 2, 6, 280, 11),
    ]
    
    vehicles = [
        Vehicle(1, 25, 1),
        Vehicle(2, 20, 2),
        Vehicle(3, 30, 3),
        Vehicle(4, 15, 1),
    ]
    
    arcs = []
    distances = {
        (1,2): 360, (2,1): 360,
        (1,3): 420, (3,1): 420,
        (1,4): 60,  (4,1): 60,
        (1,7): 45,  (7,1): 45,
        (2,3): 480, (3,2): 480,
        (2,5): 30,  (5,2): 30,
        (2,8): 60,  (8,2): 60,
        (3,6): 20,  (6,3): 20,
        (4,5): 390, (5,4): 390,
        (4,6): 450, (6,4): 450,
        (4,7): 30,  (7,4): 30,
        (5,6): 510, (6,5): 510,
        (5,8): 45,  (8,5): 45,
        (6,7): 480, (7,6): 480,
        (7,8): 420, (8,7): 420,
    }
    
    for (orig, dest), time in distances.items():
        arcs.append(Arc(orig, dest, time))
    
    return locations, orders, vehicles, arcs


def create_large_scenario() -> Tuple[List[Location], List[Order], List[Vehicle], List[Arc]]:
    locations = [Location(i, f"Hub_{i}") for i in range(1, 16)]
    
    orders = []
    for i in range(1, 51):
        origin = random.randint(1, 5)
        destination = random.randint(6, 15)
        deadline = random.randint(120, 600)
        quantity = random.randint(5, 20)
        orders.append(Order(i, origin, destination, deadline, quantity))
    
    vehicles = [Vehicle(i, random.randint(20, 40), random.randint(1, 5)) 
               for i in range(1, 11)]
    
    arcs = []
    for i in range(1, 16):
        for j in range(1, 16):
            if i != j:
                time = abs(i - j) * 10 + random.randint(10, 30)
                arcs.append(Arc(i, j, time))
    
    return locations, orders, vehicles, arcs