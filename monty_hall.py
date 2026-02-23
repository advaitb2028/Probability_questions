import random

success_no_switch = 0
success_switch = 0
trials = int(input("How many trials? "))

for i in range(trials):
    # PROBLEM SETUP
    car = random.randint(1, 3)
    match (car):
        case 1:
            goat_1 = 2
            goat_2 = 3
        case 2:
            goat_1 = 1
            goat_2 = 3
        case 3:
            goat_1 = 1
            goat_2 = 2
    
    # CONTESTANT CHOOSES A DOOR
    first_choice = random.randint(1, 3)
    
    # CONTESTANT IS ALLOWED TO SWITCH AFTER SEEING A DOOR
    new_doors = []
    new_choice = 0
    
    if first_choice == car:
        goat_shown = random.randint(1, 2)
        new_choice = goat_2 if goat_shown == 1 else goat_1
        
    # If they initially chose a goat, they will always end up picking
    # the car when they switch
    
    elif first_choice == goat_1:
        goat_shown = 2
        new_choice = car
    elif first_choice == goat_2:
        goat_shown = 1
        new_choice = car
            
    # DID CONTESTANT WIN?
    if (first_choice == car):
        success_no_switch += 1
    if (new_choice == car):
        success_switch += 1
    
    
# TALLY UP AND DISPLAY RESULTS
print("------------------------------------------")
print("Probability of winning without switching:")
print(success_no_switch, "/", trials, "=", success_no_switch / trials)
print("------------------------------------------")
print("Probability of winning with switching:")
print(f"{success_switch} / {trials} = {success_switch / trials}")
print("------------------------------------------")
