import socket
import os

HOST = "0.0.0.0"
PORT = 5001

server = socket.socket()
server.bind((HOST, PORT))
server.listen(5)

print("Receiver ready...")

while True:
    conn, addr = server.accept()
    print("Connected:", addr)

    header = conn.recv(4).decode()

    if header == "MSG ":
        length = int(conn.recv(10).decode())
        msg = conn.recv(length).decode()
        print("Message:", msg)

    elif header == "FILE":
        size = int(conn.recv(10).decode())
        name_len = int(conn.recv(4).decode())
        name = conn.recv(name_len).decode()

        with open("../transfers/" + name, "wb") as f:
            remaining = size
            while remaining > 0:
                data = conn.recv(min(4096, remaining))
                f.write(data)
                remaining -= len(data)

        print("File received:", name)

    conn.close()
