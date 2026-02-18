import random

exercises= [
    {"name":"Push-ups" , "type":"Strength" , "equipment":"None" , "difficulty":"Medium" , "target":"Upper Body"},
    {"name": "Squats" , "type": "Strength" , "equipment": "None" , "difficulty": "Easy" , "target": "Legs"},
    {"name": "Plank" , "type": "Strength" , "equipment": "None" , "difficulty": "Medium" , "target": "Core"},
    {"name": "Treadmill Run" , "type": "Cardio" , "equipment": "Treadmill" , "difficulty": "Medium" , "target": "Full Body"},
    {"name": "Cycling" , "type": "Cardio" , "equipment": "Bike" , "difficulty": "Easy" , "target": "Legs"},
    {"name": "Jump Rope" , "type": "Cardio" , "equipment": "None" , "difficulty": "Hard" , "target": "Full Body"},
    {"name": "Bicep Curls" , "type": "Strength" , "equipment": "Weights" , "difficulty": "Easy" , "target": "Upper Body"},
    {"name": "Pull-ups" , "type": "Strength" , "equipment": "Pull-up bar" , "difficulty": "Hard" , "target": "Upper Body"},
    {"name": "Yoga Stretch" , "type": "Flexibility" , "equipment": "Yoga ball" , "difficulty": "Easy" , "target": "Full Body"},
    {"name": "Hamstring Stretch" , "type": "Flexibility" , "equipment": "None" , "difficulty": "Easy" , "target": "Legs"},
]

def get_input():
    print("\n PERSONALISED WORKOUT GENERATOR")
    
    equipment = input("Available equipment (None/Treadmill/Bike/weights/Pull-up bar/Yoga ball)")
    type = input("Workout Type (Strength/Cardio/Flexibility)")
    difficulty = input("Difficulty (Easy/Medium/Hard)")
    target = input("Target area (Upper Body/Legs/Core/Full Body): ")
    num_exercises = int(input("How many Exercises do you want? "))

    return equipment, type, difficulty, target, num_exercises

def prefered_exercises(equipment,workout_type,difficulty,target):
    filtered=[]

    for ex in exercises:
        if(
            ex["type"].lower() == workout_type.lower()
            and(ex["equipment"].lower() == equipment.lower() or ex["equipment"] == "None")
            and(ex["difficulty"].lower() == difficulty.lower())
            and(ex["target"].lower() == target.lower())
        ):
            filtered.append(ex)

    return filtered 

def plan_detail(exercises):

    if exercises["type"] == "Strength":
        sets= random.randint(3,4)
        reps= random.randint(8,15)
        return f"{sets} sets × {reps} reps"
    
    elif exercises["type"] == "Cardio":
        minutes= random.randint(5,20)
        return f"{minutes} minutes"
    
    elif exercises["type"] == "Flexibility":
        seconds= random.randint(20,45)
        return f"{seconds} seconds"
    
def generate_workout(filtered_list, num_exercises):
    if len(filtered_list) == 0:
        return None

    if len(filtered_list) < num_exercises:
        num_exercises = len(filtered_list)

    return random.sample(filtered_list, num_exercises)

def display_workout(plan):
    print("\n YOUR CUSTOM WORKOUT PLAN \n")
    for i,ex in enumerate(plan, start= 1):
        details = plan_detail(ex)
        print(f"{i}. {ex['name']} — {details}")

def main():
    equipment, workout_type, difficulty, target, num_exercises = get_input()
    filtered = prefered_exercises(equipment, workout_type, difficulty, target)
    plan = generate_workout(filtered, num_exercises)

    if plan:
        display_workout(plan)
    else:
        print("\n No exercises match your criteria. Try changing options.")

if __name__ =="__main__":
    main()
