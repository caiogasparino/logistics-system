from typing import List, Optional, Dict
from collections import defaultdict
from models import Vehicle, Order, Location, Arc
from .base import Policy


class IntelligentPolicy(Policy):
    def __init__(self):
        super().__init__("Intelligent")
        self.arc_map: Dict = {}
        self.distance_matrix: Dict = {}
        self.vehicle_assignments = defaultdict(list)
    
    def initialize(self, locations: List[Location], arcs: List[Arc]):
        for arc in arcs:
            if arc.origin_id not in self.arc_map:
                self.arc_map[arc.origin_id] = {}
            self.arc_map[arc.origin_id][arc.destination_id] = arc.travel_time
        
        self._build_distance_matrix(locations, arcs)
    
    def _build_distance_matrix(self, locations: List[Location], arcs: List[Arc]):
        location_ids = [loc.id for loc in locations]
        
        for i in location_ids:
            self.distance_matrix[i] = {}
            for j in location_ids:
                if i == j:
                    self.distance_matrix[i][j] = 0
                else:
                    self.distance_matrix[i][j] = float('inf')
        
        for arc in arcs:
            self.distance_matrix[arc.origin_id][arc.destination_id] = arc.travel_time
        
        for k in location_ids:
            for i in location_ids:
                for j in location_ids:
                    if (self.distance_matrix[i][k] + self.distance_matrix[k][j] < 
                        self.distance_matrix[i][j]):
                        self.distance_matrix[i][j] = (self.distance_matrix[i][k] + 
                                                    self.distance_matrix[k][j])
    
    def get_next_action(self, vehicle: Vehicle, orders: List[Order], 
                       locations: List[Location], arcs: List[Arc], 
                       current_time: int) -> Optional[int]:
        if vehicle.current_load > 0:
            return self._find_best_delivery_location(vehicle, orders, current_time)
        
        best_pickup = self._find_best_pickup_location(vehicle, orders, current_time)
        if best_pickup:
            return best_pickup
        
        return self._find_central_location(vehicle, locations)
    
    def _find_best_delivery_location(self, vehicle: Vehicle, orders: List[Order], 
                                   current_time: int) -> Optional[int]:
        delivery_orders = [order for order in orders 
                         if order.origin_id == vehicle.current_location_id]
        
        if not delivery_orders:
            return None
        
        best_order = min(delivery_orders, 
                        key=lambda o: (o.deadline - current_time, 
                                     self.distance_matrix[vehicle.current_location_id][o.destination_id]))
        
        return best_order.destination_id
    
    def _find_best_pickup_location(self, vehicle: Vehicle, orders: List[Order], 
                                  current_time: int) -> Optional[int]:
        viable_orders = []
        for order in orders:
            if not vehicle.can_carry(order.quantity):
                continue
            
            if vehicle.current_load > 0 and vehicle.available_capacity < order.quantity:
                continue
            
            pickup_time = self.distance_matrix.get(vehicle.current_location_id, {}).get(order.origin_id, float('inf'))
            delivery_time = self.distance_matrix.get(order.origin_id, {}).get(order.destination_id, float('inf'))
            
            if pickup_time == float('inf') or delivery_time == float('inf'):
                continue
                
            total_time = current_time + pickup_time + delivery_time + 10
            
            if total_time <= order.deadline * 0.9:
                viable_orders.append((order, pickup_time, total_time))
        
        if not viable_orders:
            return None
        
        best_order = min(viable_orders, 
                        key=lambda x: (
                            x[0].deadline - current_time,
                            x[1],
                            -min(x[0].quantity, vehicle.available_capacity)
                        ))
        
        return best_order[0].origin_id
    
    def _find_central_location(self, vehicle: Vehicle, locations: List[Location]) -> int:
        centrality_scores = {}
        
        for loc in locations:
            total_distance = sum(self.distance_matrix[loc.id].get(other_loc.id, float('inf')) 
                               for other_loc in locations if other_loc.id != loc.id)
            centrality_scores[loc.id] = total_distance
        
        central_location = min(centrality_scores.keys(), key=lambda x: centrality_scores[x])
        return central_location