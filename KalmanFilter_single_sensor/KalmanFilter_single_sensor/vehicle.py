# This is the Vehicle Class

class Vehicle(object):  # This is a simplified Vehicle Mass Model
    def __init__(self, speed, acceleration):
        self.speed = speed
        self.acceleration = acceleration

    def true_Speed(self, time):
        self.speed = self.speed + self.acceleration * time

        return self.speed