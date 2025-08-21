import socket

HOST = "127.0.0.1"
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    while True:
        conn, addr = s.accept() #waits for a connection
        with conn:
            print("Connected by", addr)
            while True:
                data = conn.recv(1024) #waits for data | close
                if not data: #connection closed
                    break
                conn.sendall(data)
        print('Connection closed')
