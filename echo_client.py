import socket

SERVER_ADDRESS = ('127.0.0.1', 65432)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect(SERVER_ADDRESS)
    client_message = input('Enter your message: ')
    s.send(client_message.encode())
    data = s.recv(1024)
print(f"Received: {data.decode()}")
