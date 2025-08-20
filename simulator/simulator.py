from typing import List, Dict, Optional
from models import Location, Order, Vehicle, Arc
from policies.base import Policy
from .results import SimulationResults


class Simulator:
    def __init__(self, locations: List[Location], orders: List[Order], 
                 vehicles: List[Vehicle], arcs: List[Arc], policy: Policy):
        self.locations = {loc.id: loc for loc in locations}
        self.orders = orders.copy()
        self.vehicles = {v.id: v for v in vehicles}
        self.arcs = arcs
        self.policy = policy
        
        if hasattr(policy, 'initialize'):
            policy.initialize(locations, arcs)
        
        self.served_on_time = 0
        self.served_late = 0
        self.total_late_minutes = 0
        self.total_distance = 0
    
    def run(self, max_time: int = 480) -> SimulationResults:
        current_time = 0
        pending_orders = self.orders.copy()
        
        print(f"Starting simulation with {len(self.orders)} orders and {len(self.vehicles)} vehicles")
        print(f"Using policy: {self.policy.name}")
        
        while current_time < max_time and pending_orders:
            for vehicle in self.vehicles.values():
                if vehicle.available_at <= current_time:
                    self._process_vehicle(vehicle, pending_orders, current_time)
            
            current_time += 1
            
            if current_time % 60 == 0:
                remaining = len(pending_orders)
                print(f"Time {current_time}: {remaining} orders remaining")
        
        return SimulationResults(
            total_orders=len(self.orders),
            served_on_time=self.served_on_time,
            served_late=self.served_late,
            total_late_minutes=self.total_late_minutes,
            simulation_time=current_time,
            total_distance=sum(v.total_distance for v in self.vehicles.values())
        )
    
    def _process_vehicle(self, vehicle: Vehicle, pending_orders: List[Order], 
                        current_time: int):
        next_location_id = self.policy.get_next_action(
            vehicle, pending_orders, list(self.locations.values()), 
            self.arcs, current_time)
        
        if next_location_id is None or next_location_id == vehicle.current_location_id:
            return
        
        travel_time = self._get_travel_time(vehicle.current_location_id, next_location_id)
        if travel_time is None:
            return
        
        vehicle.total_distance += travel_time
        vehicle.current_location_id = next_location_id
        vehicle.available_at = current_time + travel_time
        
        self._process_orders_at_location(vehicle, pending_orders, 
                                       next_location_id, current_time + travel_time)
    
    def _get_travel_time(self, from_id: int, to_id: int) -> Optional[int]:
        for arc in self.arcs:
            if arc.origin_id == from_id and arc.destination_id == to_id:
                return arc.travel_time
        return None
    
    def _process_orders_at_location(self, vehicle: Vehicle, pending_orders: List[Order], 
                                  location_id: int, arrival_time: int):
        pickup_orders = [order for order in pending_orders 
                        if order.origin_id == location_id and vehicle.can_carry(order.quantity)]
        
        for order in pickup_orders[:1]:
            if vehicle.can_carry(order.quantity):
                vehicle.load(order.quantity)
                vehicle.available_at += self.locations[location_id].load_time
                print(f"Vehicle {vehicle.id} picked up order {order.id} at location {location_id}")
            else:
                print(f"Vehicle {vehicle.id} cannot pick up order {order.id} - insufficient capacity")
        
        delivery_orders = []
        for order in pending_orders:
            if order.destination_id == location_id:
                delivery_orders.append(order)
        
        for order in delivery_orders:
            if vehicle.current_load > 0:
                vehicle.unload(min(order.quantity, vehicle.current_load))
                vehicle.available_at += self.locations[location_id].load_time
                
                if arrival_time <= order.deadline:
                    self.served_on_time += 1
                else:
                    self.served_late += 1
                    self.total_late_minutes += arrival_time - order.deadline
                
                pending_orders.remove(order)
                print(f"Vehicle {vehicle.id} delivered order {order.id} at location {location_id} "
                      f"(deadline: {order.deadline}, actual: {arrival_time})")