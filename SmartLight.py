import random
import time
import timeit

intersection = {'A': {'cars': [], 'opp': [], 'police': False, 'ambulance': False, 'crash': False, 'light_state': 'red'}, 
                'B': {'cars': [], 'opp': [], 'police': False, 'ambulance': False, 'crash': False, 'light_state': 'red'}, 
                'C': {'cars': [], 'opp': [], 'police': False, 'ambulance': False, 'crash': False, 'light_state': 'red'} 
                }

def manage_lane(lane_name):
    while True: #Modifications and base case checks for given lane
    
        removed_from_lane = input(f'\nEnter car number that got moved from lane {lane_name} (enter "none" if no cars were moved): ').strip().lower()
        if removed_from_lane == 'none':
            print(f"No changes in Lane {lane_name}.")
            break
    
        elif removed_from_lane.isdigit() and f'car{removed_from_lane}' in intersection[lane_name]['cars']: #checking whether a digit was entered and whether that corresponding car number is in the lane that it's being removed from.
            popped_from_lane = intersection[lane_name]['cars'].pop(intersection[lane_name]['cars'].index(f'car{removed_from_lane}')) #collecting the removed car to append it to another lane later
            while True: #a while loop to keep on asking the user for a correct format in case of multiple incorrect format inputs.
                where_car_from_lane_went = input(f"\nWhere did car No.{removed_from_lane} go? (A, B, or C): ").strip().upper()
                if where_car_from_lane_went.isalpha() and where_car_from_lane_went in intersection: #checking whether the input is a letter and if its a valid lane in our 'intersection' dictionary.
                    intersection[where_car_from_lane_went]['cars'].append(popped_from_lane) #moving the popped element from earlier into the destination lane.
                    print(f'car No.{removed_from_lane} was successfully moved to lane {where_car_from_lane_went}')
                    break
                else:
                    print('Incorrect format, please enter either A, B, or C. ')
                    continue
            break
    
        elif removed_from_lane.isdigit() == False:
            print('Incorrect format, please enter only a number. ')
            display_cars()
            continue
    
        else:
            print(f'Car No.{removed_from_lane} is not in lane {lane_name} ')
            display_cars()
            continue

def display_cars():
    print('\n--- Current Cars in Lanes ---')
    for lane in ['A', 'B', 'C']:
        print(f"Lane {lane}: {intersection[lane]['cars']}")
    print('-----------------------------')
    
def user_configuration():

    '''If user wants to modify the configuration of the cars this function is called.'''

    display_cars()

    while True:#this whole while loop allows the user to move around cars as much as they want and keep track of the current state of the intersection, and when the user is done with the modifications, it prints out the final modified intersection.

        action = input('\nEnter the lane you want to modify (A, B, or C) or enter "done" if you are finished with your modifications: ').strip().upper()

        if action == 'DONE':
            display_cars()
            break
        elif action in intersection:
            manage_lane(action)
            display_cars()
            continue
        else:
            print('Incorrect format, please enter A, B, C, or "done".')

    

def generating_default_configuration(): #in this function, the user enters the amount of cars they need for the simulation, and based on that number, that amount of cars will be evenly (if divisible by 3) distributed into the three lanes A, B, and C.
    while True:
        total_cars = (input('\nEnter the total number of cars for the simulation: ')).strip()
        if total_cars.isdigit():
            total_cars = int(total_cars)
            break
        else:
            print('Incorrect format, please enter a number. ')
            continue
    cars = [f'car{i}' for i in range (1, total_cars + 1)] #creates a list of cars with car+car number up to specified amount of cars

    lane_names = ['A', 'B', 'C'] #this part of the code evenly disperses all of the cars among three lanes.
    for index, car in enumerate(cars):
        where_the_car_should_go = lane_names[index % 3]
        intersection[where_the_car_should_go]['cars'].append(car)

def priority_vehicles_configuration():
    '''this function is called if the user said that there are priority vehicles present, it sets the status of police or ambulance in the dictionary to True if they are present.'''
    while True:
        in_which_lane = input('\nIn which lane are priority vehicles present? (A, B, or C) ("done" to quit): ').strip().upper()
        if in_which_lane == 'DONE':
            print('Priority configuration saved.')
            break

        elif in_which_lane in intersection:
            while True:
                vehicle_type = input('\nPolice car or ambulance (police / ambulance)? ("done" to quit): ').strip().lower()
                if vehicle_type == 'done':
                    print('Priority configuration saved.')
                    return
                elif vehicle_type in ['police', 'ambulance']:
                    intersection[in_which_lane][vehicle_type] = True
                    print(f'{vehicle_type.capitalize()} added to Lane {in_which_lane}.')
                    display_state()
                    break
                else:
                    print('Incorrect format, please enter "police" or "ambulance".')

        else:
            print('Incorrect format, please enter A, B, C, or "done".')
    
def crash_configuration():
    '''prompts the user to say any lane where a crash has occurred.'''
    while True:
        lane = input('\nIn which lane did a crash occur? (A, B, or C) ("done" to quit): ').strip().upper()
        if lane == 'DONE':
            print('Crash configuration saved.')
            break
        elif lane in intersection:
            intersection[lane]['crash'] = True
            print(f'A crash flagged in Lane {lane}. This lane will remain RED.')
            display_state()
        else:
            print('Incorrect format, please enter A, B, C, or "done".')

def ask_yes_no(prompt):
    '''handles repetitive yes/no answers and is used to determine whether a configuration function is called'''
    while True:
        answer = input(prompt).strip().lower()
        if answer in ['yes', 'no']:
            return answer == 'yes'
        print('Incorrect format, please enter "yes" or "no".')





# 1. HELPER FUNCTIONS

def display_state():
    '''Show the current status of all lanes.'''
    print('\n========== CURRENT INTERSECTION STATE ==========')
    for lane in ['A', 'B', 'C']:
        data = intersection[lane]
        print(f"Lane {lane}: Waiting={len(data['cars']):2d} | "
              f"Exited(opp)={len(data['opp']):2d} | "
              f"Police={str(data['police']):5} | "
              f"Ambulance={str(data['ambulance']):5} | "
              f"Crash={str(data['crash']):5} | "
              f"Light={data['light_state'].upper()}")
    print('================================================')


def set_lights(green_lane, cars_to_clear=2):
    '''Make only one lane green, others red, and route clearing cars into other lanes\' opp lists.'''
    destination_lanes = [lane for lane in ['A', 'B', 'C'] if lane != green_lane]

    for lane in intersection:
        if lane == green_lane:
            intersection[lane]['light_state'] = 'green'
            print(f'>>> Light changed: Lane {green_lane} is now GREEN')

            # 1. Clear emergency vehicles first
            if intersection[lane]['ambulance']:
                print(f'>>> Ambulance cleared from Lane {lane}!')
                intersection[lane]['ambulance'] = False
            if intersection[lane]['police']:
                print(f'>>> Police car cleared from Lane {lane}!')
                intersection[lane]['police'] = False

            # 2. Move cars from 'cars' into another lane's 'opp' list
            cleared = 0
            while intersection[lane]['cars'] and cleared < cars_to_clear:
                passed_car = intersection[lane]['cars'].pop(0)
                target_exit = random.choice(destination_lanes)
                intersection[target_exit]['opp'].append(passed_car)
                print(f'    {passed_car} turned from Lane {lane} into Lane {target_exit}_opp')
                cleared += 1
        else:
            intersection[lane]['light_state'] = 'red'

    display_state()


def calculate_chaos_score(lane_name):
    '''
    Calculate urgency score for a lane.
    Higher score = more urgent = should get green light.
    '''
    data = intersection[lane_name]
    score = 0

    if data['ambulance']:
        score += 100              # Highest priority
    if data['police']:
        score += 80
    score += len(data['cars']) * 1  # +1 per waiting car

    if data['crash']:
        score -= 999              # Strong negative -> keep this lane RED

    return score


# 2. ALGORITHM A – Standard Cycle (Round Robin)

def algorithm_A(cycles=2, green_time=3):
    '''
    Normal mode: Lights rotate in fixed order A -> B -> C -> A ...
    Skips any lane where a crash is active.
    '''
    print('\n======= STARTING ALGORITHM A (Normal Mode) =======')
    lanes = ['A', 'B', 'C']

    for _ in range(cycles):
        for lane in lanes:
            if intersection[lane]['crash']:
                print(f'>>> Skipping Lane {lane} (CRASH DETECTED - KEEPING RED)')
                continue
            set_lights(lane, cars_to_clear=2)
            time.sleep(green_time)

    print('======= ALGORITHM A FINISHED =======')


# 3. ALGORITHM B – Dynamic Priority

def algorithm_B(threshold=15, max_steps=10, sleep_time=2):
    '''
    Smart mode:
    - Calculate Chaos Score for every lane
    - Always give green to the highest score lane
    - Keep doing this until total active chaos becomes low
    - Then hand over back to Algorithm A
    '''
    print('\n\n\n\n\n\n\n======= STARTING ALGORITHM B (Smart Mode) =======')

    step = 0
    while step < max_steps:
        # 1. Calculate score for each lane
        scores = {lane: calculate_chaos_score(lane) for lane in ['A', 'B', 'C']}
        print('Current Chaos Scores:', scores)

        # 2. Find the lane with the highest score
        best_lane = max(scores, key=scores.get)
        highest_score = scores[best_lane]

        # Guard in case all lanes are empty or crashed
        if highest_score <= 0:
            print('>>> No safe active lanes to clear (all lanes empty or crashed).')
            break

        # 3. Give green light to that lane (clears up to 3 cars per step)
        set_lights(best_lane, cars_to_clear=3)
        time.sleep(sleep_time)

        # 4. Recalculate active chaos AFTER clearing traffic
        updated_scores = {lane: calculate_chaos_score(lane) for lane in ['A', 'B', 'C']}
        total_chaos = sum(max(0, s) for s in updated_scores.values())
        print(f'Total Active Chaos Score = {total_chaos}')

        if total_chaos < threshold:
            print('\n>>> Chaos is low. Handing over to Algorithm A (Normal Mode)')
            break

        step += 1

    print('======= ALGORITHM B FINISHED =======')







def reset_benchmark_board():
    '''resets the intersection to a fresh 30-cars-per-lane state for fair timing between algorithms.'''
    for lane in ['A', 'B', 'C']:
        intersection[lane]['cars'] = [f'car{i}' for i in range(1, 31)]
        intersection[lane]['opp'] = []
        intersection[lane]['police'] = False
        intersection[lane]['ambulance'] = False
        intersection[lane]['crash'] = False
        intersection[lane]['light_state'] = 'red'


def benchmark():
    '''utilises the timeit module to test the performance (time) of our program.'''
    t_a = timeit.timeit(
        lambda: (reset_benchmark_board(), algorithm_A(cycles=2, green_time=0)),
        number=10
    )
    t_b = timeit.timeit(
        lambda: (reset_benchmark_board(), algorithm_B(threshold=15, max_steps=10, sleep_time=0)),
        number=10
    )

    print(f'\nAlgorithm A (10 runs): {t_a:.5f} seconds')
    print(f'Algorithm B (10 runs): {t_b:.5f} seconds')








def main(): #this is the main program, it prompts the user to specify the amount of cars and lets them configure the cars however they want to if they wish to do so. this main function also starts the algorithms for automated traffic decongestion.
    generating_default_configuration()
    display_cars()

    if ask_yes_no('\nDo you want to modify this intersection configuration? (yes/no): '):
        user_configuration()
    else:
        print('No changes to default configuration were made. ')

    if ask_yes_no('\nAre priority vehicles like police cars or ambulances present? (yes/no): '):
        priority_vehicles_configuration()
    else:
        print('No priority vehicles added. ')

    if ask_yes_no('\nDid a crash occur in any lane? (yes/no): '):
        crash_configuration()
    else:
        print('No crashes reported. ')

    if ask_yes_no('\nWould you like to start the automatic traffic decongestion algorithms? (yes/no): '):
        algorithm_B()
        algorithm_A()
    else:
        print('Program finished without automatic algorithms.')
        return

    if ask_yes_no('\nDo you want to run the performance benchmark? (yes/no): '):
        benchmark()
    else:
        print('Program finished.')


    


if __name__ == '__main__':
    main()
