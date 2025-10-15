import time
import random
import argparse
from datetime import datetime, timedelta

def get_random_time(start_time_str, end_time_str):
    """生成指定时间范围内的随机时刻（当天）"""
    today = datetime.today()
    start_time = today.replace(hour=int(start_time_str[:2]), 
                             minute=int(start_time_str[3:]), 
                             second=0, microsecond=0)
    end_time = today.replace(hour=int(end_time_str[:2]),
                           minute=int(end_time_str[3:]), 
                           second=0, microsecond=0)
    
    # 处理跨午夜情况
    if end_time < start_time:
        end_time += timedelta(days=1)
    
    random_seconds = random.randint(0, int((end_time - start_time).total_seconds()))
    return start_time + timedelta(seconds=random_seconds)

def is_workday(now):
    """判断是否为工作日（周一到周五）"""
    return now.weekday() < 5  # 0=Monday, 4=Friday

def should_trigger(now, time_ranges, work_day):
    """判断是否满足触发条件"""
    # 工作日检查
    if work_day and not is_workday(now):
        return False
    
    # 时间范围检查
    current_time = now.time()
    for time_range in time_ranges:
        start = datetime.strptime(time_range["start"], "%H:%M").time()
        end = datetime.strptime(time_range["end"], "%H:%M").time()
        
        # 处理跨午夜时间段
        if start <= end:
            if start <= current_time <= end:
                return time_range["value"]
        else:
            if current_time >= start or current_time <= end:
                return time_range["value"]
    return None

def main(work_day=False):
    # 定义触发规则
    trigger_rules = [
        {
            "start": "08:30",
            "end": "08:50",
            "value": 1
        },
        {
            "start": "18:20",
            "end": "19:00",
            "value": 0
        }
    ]
    
    last_trigger_day = None
    scheduled_time = None

    while True:
        now = datetime.now()
        
        # 每天重置计划时间
        if last_trigger_day != now.day:
            last_trigger_day = now.day
            scheduled_time = None

        # 检查是否需要触发
        result = should_trigger(now, trigger_rules, work_day)
        
        if result is not None:
            if scheduled_time is None:
                # 生成随机触发时间
                for rule in trigger_rules:
                    rule_start = datetime.strptime(rule["start"], "%H:%M").time()
                    rule_end = datetime.strptime(rule["end"], "%H:%M").time()
                    if rule_start <= now.time() <= rule_end:
                        scheduled_time = get_random_time(rule["start"], rule["end"])
                        break
            
            if scheduled_time and now >= scheduled_time:
                print(result)
                scheduled_time = None  # 重置避免重复触发
                time.sleep(60)  # 触发后暂停1分钟避免重复
                continue

        # 智能休眠优化
        if scheduled_time:
            sleep_time = min(60, (scheduled_time - now).total_seconds())
        else:
            sleep_time = 60  # 默认每分钟检查一次
        
        time.sleep(max(0, sleep_time))

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work-day", 
                        type=bool,
                        default=False,
                        help="True for workdays only, False for everyday")
    args = parser.parse_args()
    
    main(work_day=args.work_day)