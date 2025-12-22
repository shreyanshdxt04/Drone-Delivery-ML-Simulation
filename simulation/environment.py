import numpy as np

class Environment:
    def __init__(self):
        self.wind = np.random.uniform(0, 15)
        self.no_fly_zones = [(40,40), (60,60)]
