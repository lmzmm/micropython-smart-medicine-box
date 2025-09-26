from machine import Pin, I2S


class MAX98357:
    def __init__(self):
        self.i2s = I2S(1,
                       sck=Pin(19),
                       ws=Pin(18),
                       sd=Pin(21),
                       bits=16,
                       mode=I2S.TX,
                       rate=24000,
                       ibuf=2048,  # 增加缓冲区大小
                       format=I2S.MONO
                       )
        # 预分配缓冲区
        self.buffer = bytearray(1024)

    def play(self, sock):
        while True:
            v = sock.receive_voice()
            if v:
                self.i2s.write(v)  # 播放音频
            # 避免过于频繁的循环