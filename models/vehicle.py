from dataclasses import dataclass


@dataclass
class Vehicle:
    id: int
    capacity: int
    current_location_id: int
    current_load: int = 0
    available_at: int = 0
    total_distance: int = 0
    
    @property
    def available_capacity(self):
        return self.capacity - self.current_load
    
    def can_carry(self, quantity: int) -> bool:
        return self.available_capacity >= quantity
    
    def load(self, quantity: int):
        if self.can_carry(quantity):
            self.current_load += quantity
        else:
            raise ValueError(f"Cannot load {quantity}, available capacity: {self.available_capacity}")
    
    def unload(self, quantity: int):
        self.current_load = max(0, self.current_load - quantity)
    
    def __str__(self):
        return f"Vehicle({self.id}, loc={self.current_location_id}, load={self.current_load}/{self.capacity})"