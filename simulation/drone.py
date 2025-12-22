import numpy as np

class Drone:
    def __init__(self, position, battery=100):
        self.position = np.array(position)
        self.battery = battery

    def move(self, target, speed, wind):
        direction = target - self.position
        direction = direction / np.linalg.norm(direction)
        self.position += direction * (speed - wind * 0.05)
        self.battery -= 0.2
