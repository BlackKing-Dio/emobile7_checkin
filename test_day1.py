import datetime
import random
import time
from chinese_calendar import is_holiday as is_chinese_holiday  # 需要安装第三方库

# 配置参数（用户可修改）
# TRIGGER_ON_HOLIDAY = False  # 是否在节假日触发（True/False）
TRIGGER_ON_HOLIDAY = True  # 是否在节假日触发（True/False）

def a():
    """需要触发的目标函数"""
    print(f"{datetime.datetime.now()} - 函数a被调用")

def is_holiday_today():
    """判断今天是否节假日（包含周末）"""
    today = datetime.date.today()
    return today.weekday() >= 5 or is_chinese_holiday(today)

def generate_random_time(start_hour, start_min, end_hour, end_min):
    """生成指定时间范围内的随机时刻（精确到秒）"""
    start = datetime.datetime.combine(
        datetime.date.today(),
        datetime.time(start_hour, start_min)
    )
    end = datetime.datetime.combine(
        datetime.date.today(),
        datetime.time(end_hour, end_min)
    )
    delta = int((end - start).total_seconds())
    return start + datetime.timedelta(seconds=random.randint(0, delta))

def main_loop():
    """主循环逻辑"""
    last_check_date = None
    morning_trigger = None
    evening_trigger = None
    morning_called = False
    evening_called = False

    while True:
        now = datetime.datetime.now()
        current_time = now.time()
        today = now.date()

        # 每日初始化
        if today != last_check_date:
            last_check_date = today
            # morning_trigger = generate_random_time(8, 30, 8, 50).time()
            # evening_trigger = generate_random_time(18, 20, 19, 0).time()
            morning_trigger = generate_random_time(23, 36, 23, 40).time()
            evening_trigger = generate_random_time(23, 41, 23, 45).time()
            morning_called = False
            evening_called = False
            print(f"{now} - 今日触发时间：上午 {morning_trigger}，下午 {evening_trigger}")

        # 检查触发条件
        if TRIGGER_ON_HOLIDAY or not is_holiday_today():
            # 上午触发检查
            if not morning_called and current_time >= morning_trigger:
                a()
                morning_called = True
            
            # 下午触发检查
            if not evening_called and current_time >= evening_trigger:
                a()
                evening_called = True
        
        # 降低CPU占用
        time.sleep(10)

if __name__ == "__main__":
    try:
        main_loop()
    except KeyboardInterrupt:
        print("程序已终止")