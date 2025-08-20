from typing import List, Optional
from models import Vehicle, Order, Location, Arc


class Policy:
    def __init__(self, name: str):
        self.name = name
    
    def get_next_action(self, vehicle: Vehicle, orders: List[Order], 
                       locations: List[Location], arcs: List[Arc], 
                       current_time: int) -> Optional[int]:
        raise NotImplementedError("Subclasses must implement get_next_action")