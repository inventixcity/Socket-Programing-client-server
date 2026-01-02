import socket

IP = socket.gethostbyname(socket.gethostname())
PORT = 5566
ADDR = (IP, PORT)
SIZE = 1024
FORMAT = 'utf-8'

def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(ADDR)
    print("[CONNECTED] Connected to the server at {}:{}".format(IP, PORT))
    
    filename = input("Enter filename (e.g. index.html): ")
    request = f"GET /{filename} HTTP/1.1\r\nHost: {IP}\r\n\r\n"
    client.send(request.encode(FORMAT))

    response = client.recv(SIZE).decode(FORMAT)
    print("\n--- Server Response ---\n")
    print(response)

    client.close()

if __name__ == "__main__":
    main()
