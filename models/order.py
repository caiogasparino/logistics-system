from dataclasses import dataclass


@dataclass
class Order:
    id: int
    origin_id: int
    destination_id: int
    deadline: int
    quantity: int
    created_at: int = 0
    
    def __str__(self):
        return f"Order({self.id}: {self.origin_id}→{self.destination_id}, qty={self.quantity}, deadline={self.deadline})"