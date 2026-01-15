# OIBSIP_python-programming_taskno.7 Real-Time Python Chat
I created this project to understand how computers communicate over a network. It’s a basic chat app that lets two people (or two windows on the same computer) send and receive text messages instantly. Instead of using a third-party app, this uses a direct "handshake" between a Server and a Client.

The Tech
Python Sockets: This is the core "networking" tool. Sockets act like the endpoints of a phone call, allowing data to flow back and forth.

Threading: This is the most important part! Usually, a program can only do one thing at a time. I used "threading" to split the program's brain: one half waits for you to type, while the other half stays alert to receive incoming messages.

TCP (Streaming): I used SOCK_STREAM, which ensures that messages arrive in the correct order and don't get lost in transit.

 How it Works
1. Setting up the Server
The Server is like a shopkeeper waiting for a customer. It "binds" itself to a specific address (your local computer) and "listens" for someone to try and connect.

2. Launching the Client
The Client is the caller. It looks for the Server’s address and port number. Once it finds it, the two programs perform a "handshake" and establish a dedicated connection.

3. The Conversation Loop
Once connected, both sides enter a loop:

Sending: Whatever you type into the command line is encoded into bytes and sent across the wire.

Receiving: The program constantly checks if any new data has arrived. If it has, it decodes the bytes back into human-readable text and prints it on your screen.

4. Closing the Line
If either person types "quit," the connection is safely snipped, and the programs shut down without crashing.

The Outcome
The result is a functional, real-time messaging system. It demonstrates how modern apps like WhatsApp or Slack handle basic communication at a low level. It’s a solid foundation for anyone wanting to learn about cybersecurity, networking, or multi-user software.
