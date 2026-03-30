# This is the second speed sensor
import numpy as np

class Speed_Sensor_2(object):
    def __init__(self, speed, R_covariance):
        self.speed = speed
        self.R_covariance = R_covariance

    def observation(self, speed):
        R = np.random.normal(0, self.R_covariance, 1)
        self.speed = speed + R  # add noise to the sensor data

        return R
