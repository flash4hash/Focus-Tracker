from flask import Flask, render_template
import sqlite3
from flask import request, redirect, url_for

# Initialize the server
app = Flask(__name__)

# We need a variable to remember if Monk Mode is currently ON or OFF
monk_mode_active = False

HOSTS_PATH = r"C:\Windows\System32\drivers\etc\hosts"
REDIRECT_IP = "127.0.0.1"

shield_active = False
EXPLICIT_SITES = ["www.reddit.com", "www.twitter.com", "explicit-site-1.com"] # Add your targets here

# Website Blocking Function
def block_website(website):
            # Open the file in 'r+' (Read and Append) mode
            with open(HOSTS_PATH, 'r+') as file:
                content = file.read()

                # Only add it if it's not already in there
                if website not in content:
                    # Write the block routing to the file
                    file.write(f"\n{REDIRECT_IP}    {website}")
                    print(f"Locked down: {website}")
                else:
                    print(f"Already blocked: {website}")

def unblock_website(website):
            # Step 1: Open in 'r' (Read) mode to memorize the file
            with open(HOSTS_PATH, 'r') as file:
                lines = file.readlines()

            # Step 2: Open in 'w' (Write) mode. THIS WIPES THE FILE BLANK!
            with open(HOSTS_PATH, 'w') as file:
                # Loop through our memorized lines
                for line in lines:
                    # If the website name is NOT in the line, write it back to the file
                    if website not in line:
                        file.write(line)
                print(f"Access restored: {website}")

# Helper function to turn seconds into human-readable time
def format_time(seconds):
    if seconds < 60:
        return f"{seconds} sec"
    minutes = seconds // 60
    if minutes < 60:
        return f"{minutes} min"
    hours = minutes // 60
    rem_min = minutes % 60
    return f"{hours}h {rem_min}m"

# This tells the server what to do when you visit the homepage ("/")
@app.route("/")
def dashboard():
    connection = sqlite3.connect("focus_data.db")
    cursor = connection.cursor()
    
    # 1. NEW SQL: Grab only today's data, group by window, and sum the time
    cursor.execute('''
        SELECT window_title, SUM(time_spent_seconds) 
        FROM activity_logs 
        WHERE date(log_date) = date('now', 'localtime')
        GROUP BY window_title 
        ORDER BY SUM(time_spent_seconds) DESC
    ''')
    
    raw_logs = cursor.fetchall()
    connection.close()
    
    # 2. Format the data before sending it to HTML
    formatted_logs = []
    for log in raw_logs:
        window_name = log[0]
        total_seconds = log[1]
        readable_time = format_time(total_seconds)
        formatted_logs.append((window_name, readable_time))
    
    # 3. Send the logs AND the current state of our blocker switch to the HTML
    return render_template("index.html", logs=formatted_logs, shield_active=shield_active)


@app.route("/toggle_shield", methods=["POST"])
def toggle_shield():
    global shield_active
    shield_active = not shield_active
    
    if shield_active:
        print("Engaging Digital Shield...")
        for site in EXPLICIT_SITES:
            block_website(site)
    else:
        print("Lowering Digital Shield...")
        for site in EXPLICIT_SITES:
            unblock_website(site)
        
    return redirect(url_for("dashboard"))

if __name__ == "__main__":
    # Start the server on port 5000
    app.run(debug=True, port=5000)