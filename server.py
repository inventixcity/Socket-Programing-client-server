import socket
import threading
import os

IP = socket.gethostbyname(socket.gethostname())
PORT = 5566
ADDR = (IP, PORT)
SIZE = 1024
FORMAT = 'utf-8'

def handle_client(conn, addr):
    print(f"[NEW CONNECTION] {addr} connected.")
    try:
        request = conn.recv(SIZE).decode(FORMAT)
        print(f"\n[REQUEST from {addr}]\n{request}")

        if not request:
            return

        parts = request.split()
        if len(parts) >= 2 and parts[0] == "GET":
            filename = parts[1].lstrip("/")
            if filename == "":
                filename = "index.html" 

            if os.path.exists(filename):
                with open(filename, "r") as f:
                    body = f.read()
                response = "HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n" + body
            else:
                response = "HTTP/1.1 404 Not Found\r\nContent-Type: text/html\r\n\r\n" \
                           "<h1>404 File Not Found</h1>"
        else:
            response = "HTTP/1.1 400 Bad Request\r\nContent-Type: text/html\r\n\r\n" \
                       "<h1>400 Bad Request</h1>"

        conn.send(response.encode(FORMAT))

    except Exception as e:
        print(f"[ERROR] {addr}: {e}")
    finally:
        conn.close()
        print(f"[DISCONNECTED] {addr} disconnected.")

def main():
    print("[STARTING] Server is starting...")
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(ADDR)
    server.listen(50)
    print(f"[LISTENING] Server is listening on {IP}:{PORT}")

    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()
        print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")

if __name__ == "__main__":
    main()
