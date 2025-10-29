from controller import Robot

# Create robot instance
robot = Robot()
timestep = int(robot.getBasicTimeStep())

# --- SETUP MOTORS ONCE ---
left_motor = robot.getDevice('left wheel motor')
right_motor = robot.getDevice('right wheel motor')

left_motor.setPosition(float('inf'))  # velocity mode
right_motor.setPosition(float('inf'))

# --- INITIAL VELOCITY ---
left_motor.setVelocity(0)
right_motor.setVelocity(0)
sensor_names = ['left_ir','centor_ir', 'right_ir']  # Names of the sensors

sensors = []  # List to store sensor objects

for name in sensor_names:
    s = robot.getDevice(name)  # Get the sensor from Webots
    s.enable(timestep)         # Enable it with simulation timestep
    sensors.append(s)          # Store in the list

# --- MAIN LOOP ---
while robot.step(timestep) != -1:
    # Example: Move forward
    left_motor.setVelocity(1.0)
    right_motor.setVelocity(1.0)
    
    left_val = -1*(sensors[0].getValue())
    center_val = sensors[1].getValue()
    right_val = sensors[2].getValue()
    
    #print(left_val, center_val, right_val) 
      # Decide direction
    erro=left_val+center_val+right_val
    
    if erro > 110:
        erro1 = 1    # line on right → turn right
    elif erro < 100:
        erro1 = -1   # line on left → turn left
    elif erro > 100 and erro < 110 :
        erro1 = 0
  # line in center or lost → go straight / stop
    
    # Print values for debugging
    # print("Left:", L_active, "Center:", C_active, "Right:", R_active)
    print("Error:", erro, "Direction:", erro1)
    
    base_speed = 2.0
   

    
    if erro1 == 1:          # line on right → turn right
        left_motor.setVelocity(base_speed)
        right_motor.setVelocity(0.3 * base_speed)
        print('turn right')
    
    elif erro1 == -1:       # line on left → turn left
        left_motor.setVelocity(0.3 * base_speed)
        right_motor.setVelocity(base_speed)
        print('turn left')
    
    elif erro1 == 0:        # line in center → go straight
        left_motor.setVelocity(base_speed)
        right_motor.setVelocity(base_speed)
        print('straight')
    
 # See the values in console

    # To stop the robot, simply do:
    # left_motor.setVelocity(0)
    # right_motor.setVelocity(0)
