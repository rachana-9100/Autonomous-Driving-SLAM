import numpy as np

class KalmanFilter(object):
    def __init__(self, P, C, A, Q):
        self.P = P
        self.C = C
        self.A = A
        self.Q = Q

    def Predict(self, acceleration, speed_previous, delta_time):
        # Prediction Model: speed = A * previous speed + acceleration * delata_time
        speed_predict = self.A * speed_previous + acceleration * delta_time

        # Equation: P = A * P * A' + Q
        self.P = self.A * self.P * self.A + np.random.normal(0, self.Q, 1)

        return speed_predict

    def Update(self, speed_data_from_sensor, R, speed_predict):
        y = speed_data_from_sensor - self.C * speed_predict
        S = self.C * self.P * self.C + R
        # Equation: K = PC/(CPC + R)
        K = self.P * self.C * S ** (-1)

        speed_fused = speed_predict + K * y
        self.P = (1 - K * self.C) * self.P

        return speed_fused



