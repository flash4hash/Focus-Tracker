HOSTS_PATH = r"C:\Windows\System32\drivers\etc\hosts"
REDIRECT_IP = "127.0.0.1"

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

# --- Test Area ---
print("Initiating Monk Mode Protocol...")
# block_website("www.youtube.com")
unblock_website("www.youtube.com")