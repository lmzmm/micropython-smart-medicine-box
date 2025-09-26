import socket
import gc


class Server:
    def __init__(self):
        self.soket1 = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.soket1.settimeout(2)  # 减少超时时间
        self.addr1 = ("0.0.0.0", 12345)
        self.soket1.bind(self.addr1)

        self.soket2 = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.soket2.settimeout(2)  # 减少超时时间
        self.addr2 = ("0.0.0.0", 12346)
        self.soket2.bind(self.addr2)

        self.target_addr = "192.168.91.189"  # 服务器ip

    def receive(self):
        try:
            data, addr = self.soket1.recvfrom(128)  # 减少缓冲区大小
            return data.decode('utf-8')
        except OSError:
            # 超时或其他网络错误
            return None
        except Exception:
            # 其他异常
            return None

    def send(self, data):
        try:
            data = str(data).encode('utf-8')
            self.soket1.sendto(data, (self.target_addr, 12345))
        except OSError:
            pass  # 网络错误时忽略
        except Exception:
            pass  # 其他异常时忽略

    def send_weight(self, data):
        try:
            data = str(data).encode('utf-8')
            self.soket1.sendto(data, (self.target_addr, 12347))
        except OSError:
            pass  # 网络错误时忽略
        except Exception:
            pass  # 其他异常时忽略

    def send_voice(self, v):
        try:
            self.soket2.sendto(v, (self.target_addr, 12346))
        except OSError:
            pass  # 网络错误时忽略
        except Exception:
            pass  # 其他异常时忽略

    def receive_voice(self):
        try:
            data, addr = self.soket2.recvfrom(1024)
            return data
        except OSError:
            # 超时或其他网络错误
            return None
        except Exception:
            # 其他异常
            return None