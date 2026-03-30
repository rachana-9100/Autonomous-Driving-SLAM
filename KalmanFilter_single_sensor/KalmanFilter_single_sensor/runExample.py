# ------------------------------------------------------------ #
# ----------------------  Run this file ---------------------- #
# ------------------------------------------------------------ #
# We want to get the best estimation of the vehicle's position #
# ------------------------------------------------------------ #

import numpy as np
from vehicle import Vehicle
from speed_Sensor_1 import Speed_Sensor_1
from speed_Sensor_2 import Speed_Sensor_2
from kalmanFilter import KalmanFilter
import matplotlib.pyplot as plt


# Initialize a Vehicle(speed 0 m/s, acceleration 1 m/s^2)
vehicle = Vehicle(0, 1)
# Initialize a Speed Sensor 1(initial observation, R_covariance's mean)
speed_sensor_1 = Speed_Sensor_1(0, 0.1)
# Initialize a Speed Sensor 2(initial observation, R_covariance's mean)
speed_sensor_2 = Speed_Sensor_2(0, 0.1)
# Initialize a Kalman Filter (P, H, F for speed sensor1 and 2, Q_covariance's mean)
kalman_filter = KalmanFilter(1, 1, 1, 0.1)


# -------------------------------------- #
# --------- Simulation Start ----------- #
# -------------------------------------- #

# total simulation time = 100
run_time = 100

# Store the fused data in speed_fused
speed_fused = np.zeros(run_time)
# Store the ground truth speed data in speed_true
speed_true = np.zeros(run_time)

R1_string = ''
R2_string = ''
delta_time = 1    # set time resolution
for time in range(0, run_time):
    if time == 0:
        # First, set the initial fused speed data to the vehicle's true speed
        speed_true[time] = vehicle.speed
        speed_fused[time] = speed_true[time]
    else:
        # Then, use Kalman Filter to fuse the data from different sensors from time 2 to run_time
        speed_true[time] = vehicle.true_Speed(delta_time)   # Ground truth speed

        # Set the sensor observation and return current covariance
        R_1 = speed_sensor_1.observation(speed_true[time])
        R_2 = speed_sensor_2.observation(speed_true[time])

        # Kalman: Predict Step:
        # Based on the previous best estimation to predict the current speed
        speed_predict = kalman_filter.Predict(vehicle.acceleration, speed_fused[time-1], delta_time)

        # Kalman: Update Step:
        speed_fused[time] = kalman_filter.Update(speed_sensor_1.speed, R_1, speed_predict)

        # ---Your codes here---
        # Update the fused speed estimate with the second sensor observation and its associated noise covariance (R_2).
        speed_fused[time] = kalman_filter.Update(speed_sensor_2.speed ,R_2, speed_fused[time])  
        
        

# ---- Plot ---- #
final = plt.plot(speed_fused, label='Kalman signal')
truth = plt.plot(speed_true, label='Ground truth')

plt.legend()
plt.show()




