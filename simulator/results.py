from dataclasses import dataclass


@dataclass
class SimulationResults:
    total_orders: int
    served_on_time: int
    served_late: int
    total_late_minutes: int
    simulation_time: int
    total_distance: int
    
    @property
    def on_time_rate(self) -> float:
        return self.served_on_time / self.total_orders if self.total_orders > 0 else 0
    
    @property
    def average_delay(self) -> float:
        return self.total_late_minutes / self.served_late if self.served_late > 0 else 0
    
    def __str__(self):
        return f"""
Simulation Results:
==================
Total Orders: {self.total_orders}
Served On Time: {self.served_on_time} ({self.on_time_rate:.2%})
Served Late: {self.served_late}
Average Delay: {self.average_delay:.1f} minutes
Total Distance: {self.total_distance} units
Simulation Time: {self.simulation_time} minutes
        """