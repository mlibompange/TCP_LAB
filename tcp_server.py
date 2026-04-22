import socket

HOST = '127.0.0.1'   # Localhost
PORT = 5000          # Port to listen on

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind((HOST, PORT))

server_socket.listen(1)

print("Server is listening...")

conn, addr = server_socket.accept()
print("Connected by:", addr)

data = conn.recv(1024).decode()

print("Message from client:", data)

response = "Message received by server"
conn.send(response.encode())

conn.close()
server_socket.close()