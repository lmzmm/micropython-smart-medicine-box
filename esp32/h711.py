from machine import Pin
import utime


class Hx711:
    def __init__(self, clk_pin: int, data_pin: int):
        """
        HX711 模块初始化
        :param clk_pin: 时钟引脚号
        :param data_pin: 数据引脚号
        """
        self.clk = Pin(clk_pin, Pin.OUT)
        self.data = Pin(data_pin, Pin.IN)
        self.clk.value(0)
        self.last_value = 0

    def getValue(self) -> int:
        """
        从 HX711 获取 24 位数据
        :return: 数据值（补码格式）
        """
        # 使用更高效的等待方式
        while self.data.value():
            pass

        count = 0
        for i in range(24):
            self.clk.value(1)
            count = count << 1 | self.data.value()
            self.clk.value(0)

        self.clk.value(1)
        count ^= 0x800000  # 补码转换
        self.clk.value(0)
        self.last_value = count
        return count


class EleScale(Hx711):
    def __init__(self, clk_pin: int, data_pin: int, cap_value: float):
        """
        电子秤初始化
        :param clk_pin: 时钟引脚号
        :param data_pin: 数据引脚号
        :param cap_value: 转换因子（单位值对应的传感器输出）
        """
        super().__init__(clk_pin, data_pin)
        self.no_load_offset = self.__hx711_read()  # 初始零点偏移值
        self.cap_value = cap_value

    def __hx711_read(self, times: int = 5) -> int:
        """
        获取 HX711 的平均值
        :param times: 采样次数
        :return: 平均后的读数值
        """
        if times < 1:
            times = 1

        total = 0
        for _ in range(times):
            total += self.getValue()

        return total // times

    def tare(self):
        """
        零点校准，在空载状态下调用。
        """
        self.no_load_offset = self.__hx711_read(times=10)
        print(f"零点初始值: {self.no_load_offset}")

    def getWeight(self) -> float:
        """
        获取当前重量值
        :return: 当前重量，单位：g
        """
        raw_data = self.__hx711_read(3) - self.no_load_offset
        weight = raw_data / self.cap_value
        return max(0.0, weight)