import socket
import threading

# Server configuration
HOST = '127.0.0.1'  # Localhost (your own computer)
PORT = 65432        # A non-privileged port

def handle_messages(conn):
    """Listens for incoming messages from the client."""
    while True:
        try:
            message = conn.recv(1024).decode('utf-8')
            if not message:
                break
            print(f"\n[Client]: {message}")
            print("You: ", end="")
        except:
            break
    print("\nConnection closed.")
    conn.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(1)
    print(f"Server started on {HOST}:{PORT}. Waiting for a client...")

    conn, addr = server.accept()
    print(f"Connected by {addr}")

    # Start a thread to listen for messages so we can send messages at the same time
    thread = threading.Thread(target=handle_messages, args=(conn,))
    thread.start()

    # Main loop to send messages
    while True:
        msg = input("You: ")
        if msg.lower() == 'quit':
            conn.close()
            break
        conn.sendall(msg.encode('utf-8'))

if __name__ == "__main__":
    start_server()