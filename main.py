import socket
from datetime import datetime

# 1. Define the target
target = input("Enter the IP address to scan (e.g., 127.0.0.1): ")

print("-" * 50)
print(f"Scanning Target: {target}")
print(f"Scanning started at: {str(datetime.now())}")
print("-" * 50)

# 2. Define the range of ports to scan
# We'll scan the most common ports: 1 to 100
try:
    for port in range(1, 101):
        # Create a socket object
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # Set a timeout so it doesn't wait forever on a closed port
        socket.setdefaulttimeout(1)

        # Attempt to connect to the port
        result = s.connect_ex((target, port))

        if result == 0:
            print(f"Port {port}: OPEN")

        # Close the connection
        s.close()

except KeyboardInterrupt:
    print("\n Exiting program...")
except socket.gaierror:
    print("\n Hostname Could Not Be Resolved!")
except socket.error:
    print("\n Server not responding!")