
import socket

def start_server():
    try:
        # Create socket object
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Bind to localhost on port 12345
        server_socket.bind(('localhost', 12345))
        
        # Listen for incoming connections
        server_socket.listen(1)
        print("Server listening on port 12345...")
        
        # Accept connection
        client_socket, address = server_socket.accept()
        print(f"Connection from {address}")
        
        # Send message to client
        client_socket.send(b"Hello from server!")
        
        # Close connections
        client_socket.close()
        server_socket.close()
        
    except Exception as e:
        print(f"Server error: {e}")

if __name__ == "__main__":
    start_server()