# workout-generator
The Personalized Workout Generator is a Python-based application that creates customized workout plans based on user preferences such as available equipment, workout type, difficulty level, and target muscle group.

This project is designed to strengthen core Python concepts including data structures, control flow, and modular programming while solving a real-world problem.

Features

Accepts user input for:

Available equipment

Workout type (Cardio, Strength, Flexibility)

Difficulty level (Easy, Medium, Hard)

Target body area

Number of exercises

Filters exercises based on user preferences

Generates a randomized workout plan

Assigns appropriate sets, reps, or duration depending on exercise type

Displays a clean, formatted workout routine
How It Works

Exercise Database
A list of dictionaries stores exercises with attributes such as type, equipment, difficulty, and target area.

User Input
The program collects user preferences via the console.

Filtering Logic
Exercises are filtered based on matching criteria:

Workout type

Equipment availability

Difficulty level

Target muscle group

Workout Generation
A subset of exercises is randomly selected from the filtered list.

Plan Customization
Each exercise is assigned:

Sets and reps for strength training

Duration for cardio

Hold time for flexibility exercises

Output Display
The final workout plan is displayed in a structured format.