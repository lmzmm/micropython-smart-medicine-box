import time
import math
import array
from machine import I2S, Pin

# 初始化 I2S
sck_pin = Pin(19)
ws_pin = Pin(18)
sd_pin = Pin(21)
i2s = I2S(1, sck=sck_pin, ws=ws_pin, sd=sd_pin, bits=16, mode=I2S.TX, rate=16000, ibuf=2048, format=I2S.STEREO)


def generate_sine_wave(frequency, sample_rate, amplitude, duration):
    samples = int(sample_rate * duration)
    sine_wave = array.array("h", (int(amplitude * math.sin(2 * math.pi * frequency * i / sample_rate)) for i in range(samples)))
    return sine_wave


# 生成 5kHz 的正弦波
sine_wave = generate_sine_wave(3000, 8000, 32767, 1)

print("Test I2S.")

# 假设 i2s 已初始化
while True:
    i2s.write(sine_wave)


