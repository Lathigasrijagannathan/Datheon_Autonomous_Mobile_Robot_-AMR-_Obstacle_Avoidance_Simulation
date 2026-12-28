import numpy as np
robot_x = 0.0
robot_y = 0.0
robot_theta = 0.0
MAX_LINEAR_VELOCITY = 1.0
MAX_ANGULAR_VELOCITY = 1.0 
print("Dynamic Window Approach")
print("------------------------")
print("Robot Initial Position:",robot_x,robot_y)
print("Robot Initial Direction:",robot_theta)
obstacle_x = 2.0
obstacle_y = 1.0
print("\nUnexpected Obstacle")
print("-----------------------")
print("Obstacle Position:",obstacle_x,obstacle_y)
distance = np.sqrt((obstacle_x - robot_x) ** 2 + (obstacle_y - robot_y) ** 2)
print("\nObstacle Distance")
print("----------------------")
print("Distance:",distance,"meters")
if distance > 1.5:
    linear_velocity = 0.8
    angular_velocity = 0.0
else:
    linear_velocity = 0.3
    angular_velocity = 0.5
print("\nSafe Velocity")
print("-------------------------------")
print("Linear Velocity:",linear_velocity,"m/s")
print("Angular Velocity:",angular_velocity,"rad/s")
linear_velocities = np.linspace(0.0 ,MAX_LINEAR_VELOCITY,5)
angular_Velocities= np.linspace(-MAX_ANGULAR_VELOCITY,MAX_ANGULAR_VELOCITY,5)
print("\nPossible Velocity Combinations")
print("-----------------------------------------------")
for v in linear_velocities:
    for w in angular_Velocities:
        print("Linear:",round(v,2),"Angular:",round(w,2))
SAFE_DISTANCE = 1.0
TIME_STEP = 0.1
PREDICTION_TIME = 2.0
print("\nDWA Safety Parameters")
print("------------------------------")
print("Safe Distance:",SAFE_DISTANCE,"meters")
print("Prediction Time:",PREDICTION_TIME,"seconds")
def predict_position(x,y,theta,v,w,time):
    new_x = x+ v * np.cos(theta) * time
    new_y = y + v * np.sin(theta) * time
    new_theta = theta + w * time
    return new_x,new_y,new_theta
best_score = -float("inf")
best_velocity = (0.0,0.0)
for v in linear_velocities:
    for w in angular_Velocities:
        x = robot_x
        y = robot_y
        theta = robot_theta
        min_distance = float("inf")
        for _ in range(int(PREDICTION_TIME / TIME_STEP)):
            x,y,theta = predict_position(x,y,theta,v,w,TIME_STEP)
            distance = np.sqrt((obstacle_x - x) ** 2 + (obstacle_y -y) ** 2)
            min_distance = min(min_distance,distance)
            if min_distance > SAFE_DISTANCE:
                score = v - 0.1 * abs(w)
                if score > best_score:
                    best_score = score
                    best_velocity = (v,w)
print("\nSelected Safe Velocity")
print("----------------------------------")
print("Linear Velocity:",best_velocity[0])
print("Angular Velocity:",best_velocity[1])

