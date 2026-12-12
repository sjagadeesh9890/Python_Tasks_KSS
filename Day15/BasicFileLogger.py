# Scenario:A system logs user actions.
'''Task:
●
Take user input
●
Store logs in a file
●
Use loop to allow multiple entries
●
Handle file errors using exception handling'''

from pathlib import Path

log_path = Path("activity.log")

try:
    with log_path.open("a", encoding="utf-8") as file:
        while True:
            action = input("Enter an action or 'quit': ").strip()

            if action.lower() == "quit":
                break

            if action:
                file.write(action + "\n")

    print("Log saved to", log_path.resolve())
except OSError as error:
    print("Could not write the log:", error)
