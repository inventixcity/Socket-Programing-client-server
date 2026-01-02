# Socket Programming Project

## Overview
This project demonstrates basic socket programming concepts using Python. It consists of a simple client-server architecture and an HTML file for web-based interaction. The project is designed for educational purposes, particularly for computer networks labs, and showcases how to establish communication between a client and a server over TCP sockets.

## Features
- **TCP Server**: Listens for incoming client connections, receives messages, and sends responses.
- **TCP Client**: Connects to the server, sends messages, and displays server responses.
- **Web Interface**: `index.html` provides a simple front-end for user interaction (if integrated with the backend).

## File Structure
```
client.py      # Python script for the TCP client
server.py      # Python script for the TCP server
index.html     # HTML file for web-based interaction
```

## Requirements
- Python 3.x
- No external dependencies required for basic socket functionality

## How to Run
### 1. Start the Server
Open a terminal and run:
```bash
python3 server.py
```
The server will start and listen for incoming connections on the specified port (default: 12345).

### 2. Start the Client
Open another terminal and run:
```bash
python3 client.py
```
The client will connect to the server. You can enter messages to send to the server and receive responses.

### 3. Web Interface (Optional)
Open `index.html` in a web browser to view the front-end. (Note: Integration with the Python backend requires additional setup, such as using Flask or another web framework.)

## Code Overview
### server.py
- Creates a TCP socket
- Binds to a host and port
- Listens for incoming connections
- Handles client requests in a loop

### client.py
- Creates a TCP socket
- Connects to the server
- Sends user input to the server
- Receives and displays server responses

### index.html
- Provides a simple user interface
- Can be extended to interact with the backend using AJAX or WebSockets

## Example Usage
1. Start the server.
2. Start the client.
3. Type a message in the client terminal and press Enter.
4. The server receives the message and sends a response.
5. The client displays the server's response.

## Customization
- Change the host and port in `server.py` and `client.py` as needed.
- Extend `index.html` for richer web-based interaction.
- Add error handling, logging, or multi-client support for advanced use cases.

## Educational Objectives
- Understand the basics of socket programming
- Learn how TCP connections are established and managed
- Practice client-server communication
- Explore integration of Python backend with web front-end

## License
This project is provided for educational purposes. You may modify and distribute it as needed.

## Author
- [Your Name]
- [Your Institution]
- [Contact Information]

---
For questions or suggestions, please contact the author or open an issue in your repository.
