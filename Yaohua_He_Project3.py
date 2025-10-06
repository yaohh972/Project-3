### Creating a Basic Motion Simulator
defaultGravity = -(9.81)  # m/s^2, default value for gravity   
defaultAcceleration = 1 # m/s^2, default value for custom acceleration
validUnits = ['meters', 'feet', 'miles']  # valid units for distance
timeIntervals = []  # list to store time intervals


print("Welcome to the Basic Motion Simulator!")
print()
print("=============================================================") 

print(
" 1. Free fall — object is dropped from rest under gravity\n"

" 2. Launch upward — object is launched upward with some initial velocity.\n"

" 3. Custom mode — user enters both the acceleration and initial velocity.\n"
"--------------------------------------------------------------\n")
simMode = input("Please select a mode (1, 2, or 3): ")

simMode = int(simMode)
# prompts user to select a mode


unitChoice  = input("Would you like to use meteric(m) or imperial units(i)?\n"
                    "Enter m or i: ")
unitChoice = unitChoice.lower()
# prompts user to select unit system
if unitChoice not in ['m', 'i']:
    print("Error: Invalid unit system selected. Now using default metric units (meters).")
    unitChoice = 'm'
    units = ['meters', 'm/s', 'm/s^2']
    pass
elif unitChoice == 'i':
    defaultAcceleration *= 3.281  # convert m/s^2 to ft/s^2
    units = ['feet', 'ft/s', 'ft/s^2']
    print("You have selected imperial units (feet).")
elif unitChoice == 'm':
    units = ['meters', 'm/s', 'm/s^2']
    print("You have selected metric units (meters).")

# checks if the selected unit system is valid, if not sets to default metric units
print()


if simMode not in [1, 2, 3]:
    print("Error: Invalid mode selected. Now using default mode 1 (Free fall).")
    simMode = 1
else:
    print(f"You have selected mode {simMode}.")
    pass

if simMode == 1:
    initialVelocity = 0  # m/s
    acceleration = defaultGravity  # m/s^2
elif simMode == 2:
    initialVelocity = float(input(f"Enter the initial velocity of the object in {units[0]}: "))
    acceleration = defaultGravity  # m/s^2
elif simMode == 3:
    initialVelocity = float(input(f"Enter the initial velocity of the object in {units[1]}: "))
    acceleration = float(input(f"Enter the acceleration of the object in {units[2]}: "))
# sets initial velocity and acceleration based on selected mode

# checks if the selected mode is valid, if not sets to default mode 1
print()
print("--------------------------------------------------------------\n")

intitalPosition = input(f"Enter the initial position of the object in {units[0]}: ")
print("Enter three time intervals (in seconds) at which you want to know the position of the object.\n")
print("-----------------------------------------------\n")

userTime = input("Enter three time intervals separated by commas (e.g., 1,2,3): ")
userTime = userTime.split(',')
if len(userTime) != 3:
    print("Error: You must enter exactly three time intervals. Now using default time intervals of 1, 2, and 3 seconds.")
    userTime = ['1', '2', '3']
# checks if the user entered exactly three time intervals, if not sets to default intervals
print()

# Convert each time interval to float and store in timeIntervals (no loops)
t1 = float(userTime[0])
t2 = float(userTime[1])
t3 = float(userTime[2])
timeIntervals = [t1, t2, t3]

# prompts user to enter initial position and three time intervals
intitalPosition = float(intitalPosition)
print('--------------------------------------------------------------\n')

velocity1 = initialVelocity + acceleration * timeIntervals[0]  
velocity2 = initialVelocity + acceleration * timeIntervals[1]  
velocity3 = initialVelocity + acceleration * timeIntervals[2]
# calculates velocity at each time interval

position1 = intitalPosition + (initialVelocity * timeIntervals[0]) + (0.5 * acceleration * (timeIntervals[0] ** 2))
position2 = intitalPosition + (initialVelocity * timeIntervals[1]) + (0.5 * acceleration * (timeIntervals[1] ** 2))
position3 = intitalPosition + (initialVelocity * timeIntervals[2]) + (0.5 * acceleration * (timeIntervals[2] ** 2))
# calculates position at each time interval
print("---------------------------------------------------------------\n")
print()
print("Results:"
      "\n===============================================================")
# prints results for each time interval
if position1 < 0:
    print("Warning: The object has hit the ground.")
    print(f"At time = {timeIntervals[0]} seconds: positon = {position1:.2f} {units[0]}, velocity = {velocity1:.2f} {units[1]}")
    print()
    pass
else:
    print(f"At time = {timeIntervals[0]} seconds: positon = {position1:.2f} {units[0]}, velocity = {velocity1:.2f} {units[1]}")

print("===============================================================")

if position2 < 0:
    print("Warning: The object has hit the ground.")
    print(f"At time = {timeIntervals[1]} seconds: positon = {position2:.2f} {units[0]}, velocity = {velocity2:.2f} {units[1]}")
    print()
    pass
else:
    print(f"At time = {timeIntervals[1]} seconds: positon = {position2:.2f} {units[0]}, velocity = {velocity2:.2f} {units[1]}")

print("===============================================================")

if position3 < 0:
    print("Warning: The object has hit the ground.")
    print(f"At time = {timeIntervals[2]} seconds: positon = {position3:.2f} {units[0]}, velocity = {velocity3:.2f} {units[1]}")
    print()
    pass
else:
    print(f"At time = {timeIntervals[2]} seconds: positon = {position3:.2f} {units[0]}, velocity = {velocity3:.2f} {units[1]}")

print("===============================================================")

if position1 < 0 or position2 < 0 or position3 < 0:
    print("Note:The object is falling!!!!")
if position1 < position2 and position2 < position3:
    print("Note: The object is moving upward!!!")
# checks if the object has hit the ground at any time interval and prints a warning if so
# also checks if the object is moving upward
print()
print("Thank you for using the Basic Motion Simulator!")