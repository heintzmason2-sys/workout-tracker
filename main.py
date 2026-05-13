def log_workout():
    exercise = input("Exercise name: ")
    sets = input("Sets: ")
    reps = input("Reps: ")
    weight = input("Weight: ")

    workout = f"{exercise} | Sets: {sets} | Reps: {reps} | Weight: {weight}\n"

    with open("workouts.txt", "a") as file:
        file.write(workout)

    print("\nWorkout saved!\n")


def view_workouts():
    try:
        with open("workouts.txt", "r") as file:
            workouts = file.read()

            if workouts:
                print("\n--- Workout History ---")
                print(workouts)
            else:
                print("\nNo workouts logged yet.\n")

    except FileNotFoundError:
        print("\nNo workout file found yet.\n")


def main():
    while True:
        print("=== Workout Tracker ===")
        print("1. Log Workout")
        print("2. View Workouts")
        print("3. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            log_workout()

        elif choice == "2":
            view_workouts()

        elif choice == "3":
            print("\nGoodbye!")
            break

        else:
            print("\nInvalid option.\n")


main()
