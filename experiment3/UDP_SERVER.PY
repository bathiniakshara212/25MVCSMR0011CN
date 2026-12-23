import socket

# Server IP address and port number
HOST = "127.0.0.1"
PORT = 5000

# Create a TCP socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

# Bind socket to IP address and port
server_socket.bind((HOST, PORT))

# Listen for client connections
server_socket.listen(5)

print("DNS Server is running...")

while True:
    # Accept client connection
    client_socket, address = server_socket.accept()

    print("Connected to:", address)

    # Receive domain name from client
    domain = client_socket.recv(4096).decode().strip()

    try:
        # Resolve domain name to IP address
        ip_address = socket.gethostbyname(domain)

        response = "IP Address: " + ip_address

    except socket.gaierror:
        response = "Domain name not found."

    # Send response to client
    client_socket.sendall(response.encode())

    # Close client connection
    client_socket.close()