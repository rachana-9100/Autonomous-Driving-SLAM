import numpy as np

class KalmanFilter(object):
    def __init__(self, P, C, A, Q):
        self.P = P
        self.C = C
        self.A = A
        self.Q = Q

    def Predict(self, acceleration, speed_previous, delta_time):
        # Your code:
        # you need to return the predicted speed

        # Prediction Model: speed = A * previous speed + acceleration * delta_time
        # Prediction model for the vehicle's speed based on its previous speed, acceleration, and time interval

        speed_predict = self.A * speed_previous + acceleration * delta_time

        # Equation: P = A * P * A' + Q
        # Equation for updating the covariance matrix P, it takes into account the matrix A and the noise covariance Q.
        self.P = self.A * self.P * self.A + np.random.normal(0, self.Q, 1)
        
        # Return the predicted speed  
        return speed_predict


    def Update(self, speed_data_from_sensor, R, speed_predict):
        # Your code:
        # you need to return the fused speed

        # Calculating the difference between observed speed from sensor and predicted speed
        x = speed_data_from_sensor - self.C * speed_predict
        s = self.C * self.P * self.C + R

        # Equation: k = PC/(CPC + R)
        # Calculate the Kalman gain (how much to correct the prediction)
        k = self.P * self.C * s ** (-1)
        
        # Update the predicted speed
        speed_fused = speed_predict + k * x

        # Update the covariance matrix
        self.P = (1 - k * self.C) * self.P
        
        # Return the updated speed estimate
        return speed_fused







