# Scenario:A large log file needs to be processed.
'''Task:
●
Create a generator to read file line by line
●
Use loop to process logs
●
Use condition to filter errors
●
Count occurrences using a dictionary'''

def read_log(path):
    with open(path, encoding="utf-8") as file:
        for line in file:
            yield line.strip()


error_counts = {}

try:
    for line in read_log("system.log"):
        if line.startswith("ERROR:"):
            message = line.split(":", 1)[1].strip()
            error_counts[message] = error_counts.get(message, 0) + 1

    print("Error counts:", error_counts)
except OSError as error:
    print("Could not read the log:", error)
