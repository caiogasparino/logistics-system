from dataclasses import dataclass


@dataclass
class Arc:
    origin_id: int
    destination_id: int
    travel_time: int
    
    def __str__(self):
        return f"Arc({self.origin_id}→{self.destination_id}, time={self.travel_time})"