import socket 

# 1.创建服务器 Socket 对象
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# 2. 绑定IP和端口号
server_socket.bind(('192.168.1.234', 10086))
# 3.设置最大监听数
server_socket.listen(5)
# 4.等待链接
accept_socket, client_info = server_socket.accept()

with open('./data/test2.jpg', 'wb') as f:
    while True:
        bys = accept_socket.recv(8192)
        if not bys:
            break
        f.write(bys)
server_socket.close()