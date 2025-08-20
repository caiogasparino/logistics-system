import random
from typing import List, Optional
from models import Vehicle, Order, Location, Arc
from .base import Policy


class RandomPolicy(Policy):
    def __init__(self):
        super().__init__("Random")
    
    def get_next_action(self, vehicle: Vehicle, orders: List[Order], 
                       locations: List[Location], arcs: List[Arc], 
                       current_time: int) -> Optional[int]:
        available_destinations = [arc.destination_id for arc in arcs 
                                if arc.origin_id == vehicle.current_location_id]
        return random.choice(available_destinations) if available_destinations else None