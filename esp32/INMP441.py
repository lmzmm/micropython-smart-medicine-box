from machine import Pin, I2S
from time import sleep


class AudioStreamer:
    def __init__(self):

        # 初始化 I2S 接口
        self.i2s = I2S(0,
                       sck=Pin(26),
                       ws=Pin(27),
                       sd=Pin(25),
                       bits=16,
                       mode=I2S.RX,
                       rate=8000,
                       ibuf=2048,  # 增加缓冲区大小
                       format=I2S.MONO)
        self.run = True
        # 预分配缓冲区
        self.buffer = bytearray(1024)

    def stream_audio(self, sock):
        while self.run:
            num_bytes = self.i2s.readinto(self.buffer)
            if num_bytes > 0:  # 只发送有效数据
                # 使用预分配的缓冲区，避免重复创建对象
                sock.send_voice(self.buffer[:num_bytes])
            else:
                sleep(0.01)  # 如果没有数据，短暂休眠

    def close(self):
        self.i2s.deinit()