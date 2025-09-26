# 智能药盒终端 (Smart Medicine Box)

基于 MicroPython 和 ESP32 开发的智能药盒终端系统，具备药品管理、环境监测、语音交互等功能。

## 项目介绍

智能药盒终端是一个基于 ESP32 微控制器和 MicroPython 开发的智能设备，旨在提供一个智能化的药品管理解决方案。该系统可以监测药盒状态、环境数据，并支持远程通信和语音交互功能。

## 功能特性

- **重量检测**: 使用 HX711 传感器监测药品重量变化，判断药品取用情况
- **环境监测**: 集成 AHT10 传感器，实时监测温度和湿度
- **语音交互**: 通过 INMP441 麦克风模块和 MAX98357 音频放大器实现语音通信
- **网络通信**: 基于 UDP 协议的网络通信，与服务器进行数据交换
- **光感检测**: 使用光敏电阻检测药盒开合状态
- **提醒功能**: 通过蜂鸣器实现用药提醒和异常报警

## 硬件组成

| 模块 | 功能 | 连接引脚 |
|------|------|---------|
| HX711 | 重量传感器 | CLK: 13, DATA: 12 |
| AHT10 | 温湿度传感器 | SCL: 4, SDA: 16 |
| INMP441 | 麦克风模块 | SCK: 26, WS: 27, SD: 25 |
| MAX98357 | 音频放大器 | SCK: 19, WS: 18, SD: 21 |
| 光敏电阻 | 检测药盒开合 | 17 |
| 蜂鸣器 | 声音提醒 | 2 |

## 软件架构

系统采用模块化设计，各功能组件独立封装，通过 [main.py](file:///E:/project/py/%E8%8D%AF%E7%9B%92/micropython-smart-medicine-box/esp32/main.py) 统一调用和管理：

- [h711.py](file:///E:/project/py/%E8%8D%AF%E7%9B%92/micropython-smart-medicine-box/esp32/h711.py) - 重量传感器控制
- [AHT10.py](file:///E:/project/py/%E8%8D%AF%E7%9B%92/micropython-smart-medicine-box/esp32/AHT10.py) - 温湿度传感器控制
- [INMP441.py](file:///E:/project/py/%E8%8D%AF%E7%9B%92/micropython-smart-medicine-box/esp32/INMP441.py) - 麦克风音频采集
- [MAX98357.py](file:///E:/project/py/%E8%8D%AF%E7%9B%92/micropython-smart-medicine-box/esp32/MAX98357.py) - 音频播放控制
- [light.py](file:///E:/project/py/%E8%8D%AF%E7%9B%92/micropython-smart-medicine-box/esp32/light.py) - 光敏电阻监测
- [ring.py](file:///E:/project/py/%E8%8D%AF%E7%9B%92/micropython-smart-medicine-box/esp32/ring.py) - 蜂鸣器控制
- [server.py](file:///E:/project/py/%E8%8D%AF%E7%9B%92/micropython-smart-medicine-box/esp32/server.py) - 网络通信服务

## 工作原理

系统启动后，会初始化所有传感器和通信模块，并创建多个线程分别处理不同任务：

1. **主控线程**: 定期执行垃圾回收
2. **通信线程**: 处理来自服务器的指令
3. **药盒监测线程**: 监测药盒开合状态
4. **音频采集线程**: 实时采集并传输音频数据
5. **音频播放线程**: 播放接收到的音频数据

## 通信协议

系统通过 UDP 协议与服务器通信，使用多个端口处理不同类型的数据：

- 端口 12345: 控制指令和文本数据
- 端口 12346: 音频数据传输
- 端口 12347: 重量数据上报

支持的控制指令：
- `1`: 触发短鸣提示
- `2`: 上报当前重量
- `3`: 启动连续警告音
- `4`: 停止警告音
- `5`: 上报环境温湿度

## 安装部署

1. 将 [esp32](file:///E:/project/py/%E8%8D%AF%E7%9B%92/micropython-smart-medicine-box/esp32/) 目录下所有文件上传至 ESP32 主目录
2. 根据硬件连接情况修改各模块引脚配置
3. 修改 [server.py](file:///E:/project/py/%E8%8D%AF%E7%9B%92/micropython-smart-medicine-box/esp32/server.py) 中的服务器 IP 地址
4. 重置 ESP32 启动系统

## 使用说明

系统上电后会自动连接 WiFi 并初始化各传感器。初始化完成后会发出提示音，表示系统已准备就绪。

## 开发计划

- [ ] 增加低功耗模式
- [ ] 优化网络通信稳定性
- [ ] 添加本地存储功能
- [ ] 完善异常处理机制