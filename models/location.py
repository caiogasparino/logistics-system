from dataclasses import dataclass


@dataclass
class Location:
    id: int
    name: str
    load_time: int = 5
    
    def __str__(self):
        return f"Location({self.id}, {self.name})"