import os

# Step 2: Persistent creation (Append mode)
# This function requests the blocker and saves it at the end of the file.
def report_blocker():
    print("\n--- Project Status: New Entry ---")
    blocker = input("Enter your Daily Blocker: ")
    
    # We open in 'a' (append) mode so as not to delete the previous (Persistence)
    with open("database.txt", "a") as file:
        file.write(blocker + "\n")
    print("Status: Blocker saved successfully.")

# Step 3 & 4: Data retrieval and Error handling
# This function retrieves (fetches) the data and handles errors if the file does not exist.
def fetch_all_blockers():
    filename = "database.txt"
    
    # We check if the file exists before reading it
    if os.path.exists(filename):
        print("\n--- Fetching Team Daily Status ---")
        with open(filename, "r") as file:
            blockers = file.readlines()
            
            if not blockers:
                print("The database is currently empty.")
            else:
                # Enumeramos cada linea para que se vea profesional
                for index, line in enumerate(blockers, 1):
                    print(f"{index}. {line.strip()}")
    else:
        #Warning message if you try to read without having saved anything beforehand
        print("Warning: The 'database.txt' file does not exist yet.")

# Funcion principal para correr el programa
def main():
    print("Welcome to register of daily blocker")
    report_blocker()
    fetch_all_blockers()

if __name__ == "__main__":
    main()

# ---------------------------------------------------------
# PART 5: English Practice & Professional Communication
# ---------------------------------------------------------

# Protocol selection (The 3-C Rule):
# 1. I will reach out to the team via Slack because the file error is an immediate blocker.
# 2. If the database remains corrupted, I will log a formal ticket in Jira.
# 3. I will send an Email to the Product Owner if this affects the project timeline.

# Vocabulary integration:
# This script ensures data persistence by using the append mode to save updates 
# without the risk to overwrite information. When the team needs to review history, 
# the script will fetch records from the file. If a technical error occurs, 
# I will immediately reach out to the lead developer.