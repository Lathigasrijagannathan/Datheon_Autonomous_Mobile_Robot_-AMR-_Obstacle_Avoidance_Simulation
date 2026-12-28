# Task 2: Differential Drive Robot Kinematics

# Robot physical constraints

MAX_LINEAR_VELOCITY = 1.0  # meters per second
MAX_ANGULAR_VELOCITY = 1.0  # radians per second
MAX_ROTATIONAL_ACCELERATION = 0.5  # radians per second squared

print("AMR Robot Physical Constraints")
print("--------------------------------")
print("Maximum Linear Velocity:", MAX_LINEAR_VELOCITY, "m/s")
print("Maximum Angular Velocity:", MAX_ANGULAR_VELOCITY, "rad/s")
print("Maximum Rotational Acceleration:", MAX_ROTATIONAL_ACCELERATION, "rad/s^2")
# Robot velocity calculation

linear_velocity = 0.8
angular_velocity = 0.4

print("\nRobot Motion")
print("----------------------------")
print("Current Linear Velocity:", linear_velocity, "m/s")
print("Current Angular Velocity:", angular_velocity, "rad/s")

if linear_velocity <= MAX_LINEAR_VELOCITY:
    print("Linear Velocity: Within Limit")
else:
    print("Linear Velocity: Exceeds Limit")

if angular_velocity <= MAX_ANGULAR_VELOCITY:
    print("Angular Velocity: Within Limit")
else:
    print("Angular Velocity: Exceeds Limit")
# Rotational acceleration calculation

initial_angular_velocity = 0.2
final_angular_velocity = 0.6
time = 2.0

rotational_acceleration = (
    final_angular_velocity - initial_angular_velocity
) / time

print("\nRotational Acceleration")
print("----------------------------")
print("Initial Angular Velocity:", initial_angular_velocity)
print("Final Angular Velocity:", final_angular_velocity)
print("Time:", time, "seconds")
print("Rotational Acceleration:", rotational_acceleration, "rad/s^2")

if rotational_acceleration <= MAX_ROTATIONAL_ACCELERATION:
    print("Rotational Acceleration: Within Limit")
else:
    print("Rotational Acceleration: Exceeds Limit")
# Differential Drive Wheel Velocity

wheel_radius = 0.1
wheel_base = 0.5

left_wheel_velocity = (
    linear_velocity - (angular_velocity * wheel_base / 2)
) / wheel_radius

right_wheel_velocity = (
    linear_velocity + (angular_velocity * wheel_base / 2)
) / wheel_radius

print("\nDifferential Drive Wheel Velocities")
print("-----------------------------------")
print("Left Wheel Velocity:", left_wheel_velocity, "rad/s")
print("Right Wheel Velocity:", right_wheel_velocity, "rad/s")
# Wheel Velocity Limit Validation

MAX_WHEEL_VELOCITY = 10.0

print("\nWheel Velocity Validation")
print("----------------------------")

if abs(left_wheel_velocity) <= MAX_WHEEL_VELOCITY:
    print("Left Wheel: Within Limit")
else:
    print("Left Wheel: Exceeds Limit")

if abs(right_wheel_velocity) <= MAX_WHEEL_VELOCITY:
    print("Right Wheel: Within Limit")
else:
    print("Right Wheel: Exceeds Limit")
# Rotational Acceleration Limit Enforcement

max_change = MAX_ROTATIONAL_ACCELERATION * time

allowed_change = max(
    -max_change,
    min(final_angular_velocity - initial_angular_velocity, max_change)
)

limited_angular_velocity = initial_angular_velocity + allowed_change

print("\nRotational Acceleration Control")
print("--------------------------------")
print("Requested Angular Velocity:", final_angular_velocity)
print("Limited Angular Velocity:", limited_angular_velocity)