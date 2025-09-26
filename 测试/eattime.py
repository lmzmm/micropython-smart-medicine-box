import datetime


class EatTime:
    def __init__(self, day, times):
        self.times = times
        self.eat_time = 8
        self.ts = [day]
        self.first_time = datetime.datetime.now().replace(hour=self.eat_time, minute=0, second=0, microsecond=0)
        self.get_time()

    # 生成吃药时间列表 【天数，每天吃药时间】
    def get_time(self):

        if self.times == 3:
            self.ts.extend([[self.first_time.replace(hour=4, minute=0, second=0, microsecond=0), self.first_time.replace(hour=10, minute=0, second=0, microsecond=0), 8],
                            [self.first_time.replace(hour=10, minute=0, second=0, microsecond=0), self.first_time.replace(hour=15, minute=0, second=0, microsecond=0), 14],
                            [self.first_time.replace(hour=15, minute=0, second=0, microsecond=0), self.first_time.replace(hour=23, minute=59, second=0, microsecond=0), 20]])
        elif self.times == 2:
            self.ts.extend([[self.first_time.replace(hour=5, minute=0, second=0, microsecond=0), self.first_time.replace(hour=12, minute=0, second=0, microsecond=0), 8],
                            [self.first_time.replace(hour=12, minute=0, second=0, microsecond=0), self.first_time.replace(hour=23, minute=59, second=59, microsecond=0), 14]])

    # 吃药时间间隔判断
    def jud(self, now_time):
        try:
            now_time = datetime.datetime.strptime(now_time, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            return "时间格式错误，请输入YYYY-MM-DD HH:MM:SS格式"

        if self.ts[0] > 1 and now_time.date() == self.first_time.date():
            self.first_time += datetime.timedelta(days=self.ts[0])
            return self.first_time
        elif self.ts[0] == 1 and self.times == 1:
            self.first_time += datetime.timedelta(days=self.ts[0])
            return self.first_time
        else:
            for i in range(1, len(self.ts)):
                n = self.ts[i]
                if n[0] <= now_time < n[1]:
                    if i == self.times:
                        self.first_time += datetime.timedelta(days=1)
                        del (self.ts[1:])
                        self.get_time()
                        return self.first_time
                    return self.first_time.replace(hour=self.ts[i + 1][2])


if __name__ == '__main__':
    day, times = map(int, input('设置吃药时间(天 次)').split())
    eat = EatTime(day, times)
    now = input('请输入吃药时间 (格式：YYYY-MM-DD HH:MM:SS)：')
    print('下一次吃药:', eat.jud(now))

