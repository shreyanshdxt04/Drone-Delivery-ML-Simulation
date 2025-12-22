import matplotlib.pyplot as plt
from drone import Drone
from environment import Environment
import numpy as np

env = Environment()
drone = Drone([10, 10])
target = np.array([80, 80])

while np.linalg.norm(drone.position - target) > 2:
    drone.move(target, speed=3, wind=env.wind)

    plt.clf()
    plt.scatter(drone.position[0], drone.position[1], c="blue")
    plt.scatter(target[0], target[1], c="green")
    plt.pause(0.05)

plt.show()
