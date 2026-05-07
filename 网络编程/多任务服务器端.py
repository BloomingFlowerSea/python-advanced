import socket 

# 1.创建服务器 Socket 对象
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# 2. 绑定IP和端口号
server_socket.bind(('127.0.0.1', 10086))
# 3.设置最大监听数
server_socket.listen(5)
while True:
    # 4.等待链接
    accept_socket, client_info = server_socket.accept()
    # 5.给客服端发消息
    accept_socket.send(b'Welcome To Socket')
    # 6.发送消息并打印
    print(accept_socket.recv(1024).decode('utf-8'))
    # 7.释放资源
    accept_socket.close()