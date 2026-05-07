import socket

# 1. 创建客户端 socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. 连接服务器（必须和服务端的 IP、端口 一致）
client_socket.connect(('127.0.0.1', 10086))

with open('./data/pi.jpg', 'rb') as f:
    while True:
        data = f.read(8192)
        client_socket.sendall(data)
        if not data:
            break
client_socket.close()