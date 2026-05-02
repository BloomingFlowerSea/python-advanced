import socket

# 1. 创建客户端 socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. 连接服务器（必须和服务端的 IP、端口 一致）
client_socket.connect(('127.0.0.1', 10086))

# 3. 接收服务端发来的消息
recv_data = client_socket.recv(1024)
print("服务端说：", recv_data.decode('utf-8'))

# 4. 给服务端回消息
client_socket.send(b'Hello Server, I am client!')

# 5. 关闭
client_socket.close()