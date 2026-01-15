import socket
import threading

HOST = '127.0.0.1'
PORT = 65432

def receive_messages(client_socket):
    """Listens for messages from the server."""
    while True:
        try:
            message = client_socket.recv(1024).decode('utf-8')
            if not message:
                break
            print(f"\n[Server]: {message}")
            print("You: ", end="")
        except:
            break

def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client.connect((HOST, PORT))
        print("Connected to the server!")
    except ConnectionRefusedError:
        print("Could not connect. Is the server running?")
        return

    # Start a thread to receive messages
    thread = threading.Thread(target=receive_messages, args=(client,))
    thread.start()

    # Main loop to send messages
    while True:
        msg = input("You: ")
        if msg.lower() == 'quit':
            client.close()
            break
        client.sendall(msg.encode('utf-8'))

if __name__ == "__main__":
    start_client()