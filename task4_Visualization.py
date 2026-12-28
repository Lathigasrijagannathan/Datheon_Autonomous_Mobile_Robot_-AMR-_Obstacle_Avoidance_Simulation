import numpy as np
import matplotlib.pyplot as plt 
from matplotlib.animation import FuncAnimation
robot_x = [0,1,2,3,4,5]
robot_y = [0,0,1,2,2,3]
obstacle_x = 3
obstacle_y = 3
print("Robot Trajectory Data Loaded ")
linear_velocity = [0.0,0.5,0.8,0.3,0.5,0.7]
angular_velocity = [0.0,0.1,0.5,0.8,0.2,0.0]
time_steps = [0,1,2,3,4,5]
fig , ax = plt.subplots(figsize=(8,6))
ax.set_title("AMR Robot Trajectory")
ax.set_xlabel("X position")
ax.set_ylabel("Y position")
ax.plot(robot_x,robot_y,"b--",label = "Robot path")
ax.scatter(
    obstacle_x,
    obstacle_y,
    color="red",
    marker ="X",
    s = 150,
    label="Obstacle"
)
ax.grid(True)
ax.legend()
robot,= ax.plot([],[],"go",markersize=12,label="AMR Robot")
def update(frame):
       robot.set_data([robot_x[frame]],[robot_y[frame]])
       return robot,    
ax.set_xlim(-1,6)
ax.set_ylim(-1,5)
ani = FuncAnimation(
       fig,
       update,
       frames=len(robot_x),
       interval=1000,
       blit=False,
       repeat=True
)
plt.figure(figsize=(8,5))
plt.plot(time_steps,linear_velocity,"b-o",label="Linear Velocity")
plt.plot(time_steps,angular_velocity,"r-o",label="Angular Velocity")
plt.xlabel("Time(seconds)")
plt.ylabel("Velocity")
plt.title("Robot Velocity Profiles")
plt.grid(True)
plt.legend()
avoidance_x = [2,3,4]
avoidance_y = [1,2,2]
plt.figure(figsize=(8,5))
plt.plot(avoidance_x,avoidance_y,"g-o",label = "Avoidance Path")
plt.scatter(
       obstacle_x,
       obstacle_y,
       color="red",
       s=150,
       label="obstacle"
)
plt.title("Collision Avoidance Maneuver")
plt.xlabel("X position")
plt.ylabel("Y position")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.pause(0.1)
plt.show()