Autonomous Mobile Robot (AMR) Obstacle Avoidance Simulation

Project Overview

This project focuses on developing an Autonomous Mobile Robot (AMR) simulation for warehouse navigation, path planning, robot motion control, and obstacle avoidance.

The project uses Python to demonstrate global path planning, differential drive kinematics, local obstacle avoidance, and robot trajectory visualization.

Technologies Used

- Python 3.10
- NumPy
- Matplotlib
- SciPy
- Pandas

Project Structure

Datheon_AMR_Project/
│
├── task1_grid.py
├── task1_visualization.py
├── task2_kinematics.py
├── task3_dwa.py
├── task4_Visualization.py
└── README.md

Task 1: Warehouse Grid Map Representation & Global A* Planner

- Created a 5×5 warehouse grid.
- Defined robot start position and goal position.
- Represented obstacles in the warehouse environment.
- Implemented the A* path planning algorithm.
- Used Manhattan distance as the heuristic.
- Visualized the planned robot path using Matplotlib.

Files:

- "task1_grid.py"
- "task1_visualization.py"

Task 2: Differential Drive Robot Kinematics & Velocity Limits

- Demonstrated differential drive robot motion.
- Defined linear and angular velocity limits.
- Calculated wheel velocities.
- Demonstrated rotational acceleration.
- Applied velocity and acceleration constraints.

File:

- "task2_kinematics.py"

Task 3: Dynamic Window Approach (DWA) for Sudden Obstacles

- Represented an unexpected obstacle.
- Generated candidate linear and angular velocities.
- Predicted robot positions.
- Evaluated obstacle clearance.
- Selected a candidate velocity based on safety and movement score.

File:

- "task3_dwa.py"

Task 4: Interactive Simulation Visualization & Benchmarking

- Visualized the AMR robot trajectory.
- Displayed linear and angular velocity profiles.
- Demonstrated a collision avoidance path.
- Created robot movement animation using Matplotlib.
- Enabled repeating animation playback.

File:

- "task4_Visualization.py"

How to Run the Project

Install the required libraries:

python -m pip install numpy matplotlib scipy pandas

Run each Python file from the project directory:

python task1_grid.py
python task1_visualization.py
python task2_kinematics.py
python task3_dwa.py
python task4_Visualization.py

Project Objective

The objective is to demonstrate the fundamental concepts of autonomous mobile robot navigation, motion control, path planning, and obstacle avoidance in a simulated warehouse environment.

Project Outcome

This project demonstrates the implementation of four AMR development milestones using Python, including global planning, robot kinematics, local obstacle avoidance, and visualization.

Internship Project: Datheon – Autonomous Mobile Robot (AMR) Obstacle Avoidance Simulation
