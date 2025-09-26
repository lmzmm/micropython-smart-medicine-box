import socket


class Com:
    def __init__(self):
        self.address = ('100.68.139.100', 12345)
        # 创建UDP套接字
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.bind(('0.0.0.0', 12345))
        self.sock.settimeout(5)

    def send_pcm_file(self, pcm_file):
        """通过 UDP 发送 PCM 数据"""
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

        with open(pcm_file, "rb") as f:
            while True:
                chunk = f.read(1024)  # 每次发送 1024 字节
                if not chunk:
                    break
                sock.sendto(chunk,self.address)  # 发送数据

        print(f"PCM 数据已发送")

    def operate(self):
        print('1.响铃')
        print('2.查看重量')
        print('3.开启警报')
        print('4.关闭警报')
        print('5温度湿度')
        n = input()
        # self.sock.sendto(data, self.address)
        if n == '5':
            try:
                data, addr = self.sock.recvfrom(1024)
            except socket.timeout:
                print('超时')
            else:
                data1, data2 = data.decode('utf-8')
                data1, data2 = float(data1), float(data2)
                print(data1, data2)


if __name__ == '__main__':
    com = Com()
    while True:
        com.operate()

