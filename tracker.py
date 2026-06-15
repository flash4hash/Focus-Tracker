import pygetwindow as gw
import time
import sqlite3

print("Starting the database-connected tracker... Press Ctrl+C to stop.")

# 1. Open a connection to our database brain
connection = sqlite3.connect("focus_data.db")
cursor = connection.cursor()

# These are our "memory" variables. They start empty.
previous_window_title = None
time_spent = 0

# The interval (in seconds) between each check
CHECK_INTERVAL = 2

# --- THE SMART FILTER LIST ---
# Add any junk titles your OS throws at you in here
IGNORE_LIST = [
    "Task Switching", 
    "Taskbar", 
    "Search", 
    "Cortana", 
    "Program Manager",
    "" # Sometimes the OS returns a blank string when clicking empty space
]

# We use a 'try' block so that when you press Ctrl+C, it closes safely without corrupting data
try:
    # This is an infinite loop that runs forever until we stop it
    while True:
        # Ask the operating system for the window currently in focus
        active_window = gw.getActiveWindow()
    
        # Check if a window is actually open and focused
        if active_window is not None:
            current_window_title = active_window.title
        else:
            current_window_title = "Desktop/Unknown"

        if current_window_title in IGNORE_LIST:
            time.sleep(CHECK_INTERVAL)
            continue
    
        # 2. Check if this is the first time the script is running
        if previous_window_title is None:
            previous_window_title = current_window_title
    
        # 3. Compare the current window to the previous window
        if current_window_title == previous_window_title:
            time_spent += CHECK_INTERVAL
        else:
            print(f"Saving to database: {time_spent} seconds on '{previous_window_title}'")
    
            # --- THE NEW DATABASE CODE ---
            # Tell the database to insert a new row with our data
            cursor.execute('''
                INSERT INTO activity_logs (window_title, time_spent_seconds)
                VALUES (?, ?)
            ''', (previous_window_title, time_spent))
            
            # Commit (save) the changes permanently to the file
            connection.commit()
            # -----------------------------
            
            # Reset the stopwatch for the NEW window
            time_spent = CHECK_INTERVAL
            # Update our memory to remember this new window title
            previous_window_title = current_window_title
            
        # Pause the code for 2 seconds before looping again
        time.sleep(CHECK_INTERVAL)

except KeyboardInterrupt:
    # This runs exactly when you press Ctrl+C
    print("\nTracker stopped. Closing database connection safely.")
    connection.close()