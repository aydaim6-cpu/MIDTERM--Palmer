"""
Socket Server Implementation
This script implements a basic TCP socket server that listens for client connections
and exchanges messages with connected clients.
Author: Student Name
Date: 2026-06-07
"""

import socket
import sys
import threading

# Server configuration
HOST = 'localhost'  # Bind to localhost (127.0.0.1)
PORT = 5000         # Port number to listen on
BACKLOG = 5         # Maximum number of queued connections
BUFFER_SIZE = 1024  # Size of data buffer in bytes


def handle_client(client_socket, client_address):
    """
    Handle communication with a connected client.
    
    Args:
        client_socket: Socket object for the connected client
        client_address: Tuple containing client IP and port
    """
    print(f"[CONNECTION] New client connected from {client_address[0]}:{client_address[1]}")
    
    try:
        while True:
            # Receive data from client
            data = client_socket.recv(BUFFER_SIZE)
            
            if not data:
                # Client closed connection (empty data means disconnection)
                print(f"[DISCONNECT] Client {client_address[0]}:{client_address[1]} disconnected")
                break
            
            # Decode and display received message
            message = data.decode('utf-8')
            print(f"[RECEIVED from {client_address[0]}:{client_address[1]}] {message}")
            
            # Send acknowledgment response back to client
            response = f"Server received: {message}"
            client_socket.send(response.encode('utf-8'))
            print(f"[SENT to {client_address[0]}:{client_address[1]}] {response}")
    
    except Exception as e:
        print(f"[ERROR] Error handling client {client_address}: {e}")
    
    finally:
        # Close the client socket
        client_socket.close()
        print(f"[CLOSED] Connection closed for {client_address[0]}:{client_address[1]}")


def start_server():
    """
    Start the TCP socket server and listen for incoming connections.
    """
    # Create a TCP/IP socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        # Bind the socket to the port
        # AF_INET: IPv4 address family
        # SOCK_STREAM: TCP protocol
        server_socket.bind((HOST, PORT))
        
        # Listen for incoming connections
        server_socket.listen(BACKLOG)
        print(f"[SERVER STARTED] Listening on {HOST}:{PORT}")
        print("[INFO] Waiting for client connections... (Press Ctrl+C to stop)")
        
        while True:
            # Accept a client connection
            client_socket, client_address = server_socket.accept()
            
            # Handle client in a separate thread to support multiple clients
            client_thread = threading.Thread(
                target=handle_client,
                args=(client_socket, client_address),
                daemon=True
            )
            client_thread.start()
    
    except OSError as e:
        print(f"[ERROR] Failed to bind to {HOST}:{PORT}: {e}")
        print("[HINT] The port may already be in use. Try a different port or wait a moment.")
        sys.exit(1)
    
    except KeyboardInterrupt:
        print("\n[SERVER SHUTDOWN] Shutting down server...")
    
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")
    
    finally:
        # Close the server socket
        server_socket.close()
        print("[SERVER STOPPED] Server socket closed")


if __name__ == "__main__":
    start_server()
