import pyttsx3
from pydub import AudioSegment
import os

# 初始化 pyttsx3 引擎
engine = pyttsx3.init()

# 获取可用语音列表
voices = engine.getProperty('voices')

# 选择支持中文的语音
for voice in voices:
    if "zh" in voice.id or "chinese" in voice.id:
        engine.setProperty('voice', voice.id)
        break

# 设置语速、音量
engine.setProperty('rate', 150)  # 语速
engine.setProperty('volume', 1)  # 音量


# 文字转换为语音并保存为 WAV 格式
def text_to_wav(text, output_file="output.wav"):
    engine.save_to_file(text, output_file)
    engine.runAndWait()
    print(f"音频已保存为 {output_file}")


# 将 WAV 文件转换为 PCM 格式
def wav_to_pcm(wav_file="output.wav", pcm_file="output.pcm"):
    # 使用 pydub 加载 WAV 文件
    audio = AudioSegment.from_wav(wav_file)

    # 转换为 16-bit PCM 格式并保存
    audio = audio.set_frame_rate(16000).set_channels(1).set_sample_width(2)  # 16kHz, 单声道, 16-bit
    audio.export(pcm_file, format="raw")
    print(f"音频已保存为 {pcm_file}")


# 主函数
def start(text):

    # 将文字转换为 WAV 格式
    text_to_wav(text)

    # 将 WAV 格式的音频转换为 PCM 格式
    wav_to_pcm()

    # 删除临时的 WAV 文件（可选）
    if os.path.exists("output.wav"):
        os.remove("output.wav")
        print("临时 WAV 文件已删除。")

    send_pcm_file("output.pcm")
    if os.path.exists("output.pcm"):
        os.remove("output.pcm")
