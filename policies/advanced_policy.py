import random
from typing import List, Optional
from models import Vehicle, Order, Location, Arc
from .base import Policy
from .intelligent_policy import IntelligentPolicy


class AdvancedPolicy(Policy):
    def __init__(self):
        super().__init__("Advanced")
        self.intelligent_policy = IntelligentPolicy()
        self.performance_history = []
        self.learning_rate = 0.1
    
    def initialize(self, locations: List[Location], arcs: List[Arc]):
        self.intelligent_policy.initialize(locations, arcs)
    
    def get_next_action(self, vehicle: Vehicle, orders: List[Order], 
                       locations: List[Location], arcs: List[Arc], 
                       current_time: int) -> Optional[int]:
        base_action = self.intelligent_policy.get_next_action(
            vehicle, orders, locations, arcs, current_time)
        
        return self._apply_learning_adjustment(base_action, vehicle, current_time)
    
    def _apply_learning_adjustment(self, base_action: Optional[int], 
                                  vehicle: Vehicle, current_time: int) -> Optional[int]:
        if random.random() < 0.1:
            available_destinations = list(self.intelligent_policy.arc_map.get(
                vehicle.current_location_id, {}).keys())
            if available_destinations:
                return random.choice(available_destinations)
        
        return base_action