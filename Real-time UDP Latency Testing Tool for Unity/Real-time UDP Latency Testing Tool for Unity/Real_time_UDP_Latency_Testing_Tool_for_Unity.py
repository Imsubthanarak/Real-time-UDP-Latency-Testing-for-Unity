
import struct
import random
import socket
import time

# Target configuration
UDP_IP = "127.0.0.1"
UDP_PORT = 5005
TARGET_FPS = 60.0

# Initialize socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print(f"Streaming random Vector3 to Unity at {TARGET_FPS}Hz...")

def generate_unity_vector3(min_val, max_val):
    # Generate three random floats for X, Y, and Z axes
    x = random.uniform(min_val + 1, max_val + 1)
    # y = random.uniform(min_val, max_val)
    y = 0.1
    z = random.uniform(min_val, max_val)

    data = struct.pack('<fff', x, y, z)
    
    # Return formatted string ready for Unity parsing or JSON
    return data

try:
    while True:
        pos = generate_unity_vector3(0,1)
        
        # Convert string to bytes and send
        sock.sendto(pos, (UDP_IP, UDP_PORT))
        
        print(f"Sent: {pos}")
        time.sleep(1.0 / TARGET_FPS) # Send every 1 second
except KeyboardInterrupt:
    print("Sender stopped.")
finally:
    sock.close()