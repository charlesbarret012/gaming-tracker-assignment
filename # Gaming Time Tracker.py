# Gaming Time Tracker
# This program tracks how many hours a user games per day and estimates their total gaming time for the week.

print("Welcome to the Gaming Time Tracker!")

# Ask the user how many hours they gamed today
# Convert input to a number and handle errors
while True:
    hours = input("How many hours did you game today? ")

    try:
        hours = float(hours)
        break            # input was valid, exit loop
    except ValueError:
        print("Invalid input. Please enter a number (example: 2 or 3.5).")

# Calculate weekly gaming estimate
weekly_hours = hours * 7

# Display the result clearly
print(f"At this pace, you will game about {weekly_hours} hours this week.")
