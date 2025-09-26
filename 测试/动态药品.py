class SmartMedTracker:
    def __init__(self):
        # 系统状态
        self.state = {
            'current_weight': None,  # 当前重量（克）
            'estimated_count': None,  # 估计数量
            'unit_weight_est': None,  # 单位重量估计值
            'confidence': 0.0,  # 置信度（0-1）
            'history': []  # 操作记录（最多保存50条）
        }

        # 学习参数
        self.learning_rate = 0.8  # 学习率
        self.min_samples = 3  # 开始估计所需最小样本

    def process_measurement(self, new_weight):
        """
        处理新测量值
        :param new_weight: float - 用户输入的新重量（克）
        :return: (操作类型, 变化数量, 估计总量)
        """
        if new_weight < 0:
            raise ValueError("重量值不能为负")

        if self.state['current_weight'] is None:
            self._cold_start(new_weight)
            return '初始化', 0, 0

        # 计算重量变化
        delta = new_weight - self.state['current_weight']

        if len(self.state['history']) < self.min_samples:
            action, delta_count = self._learning_phase(delta)
        else:
            action, delta_count = self._stable_phase(delta)

        self._update_state(new_weight, delta_count, action)
        return action, delta_count, self.state['estimated_count']

    def _cold_start(self, first_weight):
        """系统首次测量"""
        self.state.update({
            'current_weight': first_weight,
            'estimated_count': 0,
            'unit_weight_est': None,
            'confidence': 0.3
        })

    def _learning_phase(self, delta):
        """学习阶段"""
        if abs(delta) > 0.5:  # 设定最小变化阈值
            if self.state['unit_weight_est'] is None:
                unit_est = abs(delta)
                delta_count = 1 if delta > 0 else -1
            else:
                delta_count = int(round(delta / self.state['unit_weight_est']))
                unit_est = abs(delta / delta_count)

            self.state['unit_weight_est'] = self._update_estimate(unit_est)
            self.state['confidence'] = min(0.7, self.state['confidence'] + 0.2)
            return ('添加' if delta > 0 else '服用', abs(delta_count))
        return ('观察', 0)

    def _stable_phase(self, delta):
        """稳定阶段"""
        if self.state['unit_weight_est'] is None:
            return '观察', 0

        delta_count = int(round(delta / self.state['unit_weight_est']))
        return ('添加' if delta_count > 0 else '服用', abs(delta_count))

    def _update_estimate(self, new_est):
        """更新单位重量估计"""
        if self.state['unit_weight_est'] is None:
            return new_est
        return 0.8 * self.state['unit_weight_est'] + 0.2 * new_est

    def _update_state(self, new_weight, delta_count, action):
        """更新状态"""
        self.state['current_weight'] = new_weight
        if self.state['estimated_count'] is None:
            self.state['estimated_count'] = delta_count
        else:
            self.state['estimated_count'] += delta_count

        self.state['history'].append({
            'weight': new_weight,
            'action': action,
            'delta': delta_count
        })
        if len(self.state['history']) > 50:
            self.state['history'].pop(0)


def manual_input_mode():
    """
    手动输入模式：
    - 输入数值 ➝ 计算重量变化
    - 输入 'q' 退出
    - 输入 'reset' 复位
    """
    tracker = SmartMedTracker()

    print("\n药品追踪系统 - 手动输入模式")
    print("请输入重量（单位：克），或输入 'q' 退出，'reset' 复位系统。")

    while True:
        user_input = input("\n请输入当前重量（g）：").strip()

        if user_input.lower() == 'q':
            print("退出程序...")
            break

        if user_input.lower() == 'reset':
            tracker = SmartMedTracker()
            print("系统已重置！")
            continue

        try:
            weight = float(user_input)
            action, delta, total = tracker.process_measurement(weight)

            print(f"\n操作判断：{action} {delta} 片")
            print(f"当前状态：")
            print(f"- 总重量：{weight}g")
            print(f"- 估计总量：{total}片")
            if tracker.state['unit_weight_est']:
                print(f"- 估计单位重量：{tracker.state['unit_weight_est']:.2f}g")
            else:
                print("- 单位重量：尚未估计")

        except ValueError:
            print("无效输入，请输入一个数值")


if __name__ == "__main__":
    manual_input_mode()
