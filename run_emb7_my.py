import datetime
import random
import time
from chinese_calendar import is_holiday as is_chinese_holiday  # 需要安装第三方库
import json
import requests
import base64
import urllib

# 配置参数（用户可修改）
# TRIGGER_ON_HOLIDAY = False  # 是否在节假日触发（True/False）
TRIGGER_ON_HOLIDAY = True  # 是否在节假日触发（True/False）

import json
import requests
import base64
import urllib

## 新疆将二矿
# origin_address = '中国昌吉回族自治州奇台县每日每夜二矿二店'
# longitude = 90.15349772135413
# latitude = 44.663675944010419

## 枣庄
# origin_address = '山东省枣庄市山亭区'
# longitude = 117.415532
# latitude = 35.103057

## 中联
origin_address1 = '新疆维吾尔自治区昌吉回族自治州奇台县'
origin_address2 = '中国昌吉回族自治州奇台县生产路'
longitude = 90.32434624565973
latitude = 44.51056613498264

# emdeviceid 设备id，每个设备一个值
access_token = 'e9e03008477ee7038237da60e86cfb7b'
emaccesstk = 'e9e03008477ee7038237da60e86cfb7b'
emheadercode = 'e9e03008477ee7038237da60e86cfb7b'
emdeviceid = '99a82874-0b87-40ee-9975-9567b7ae146c'
languageidweaver = '318'
loginidweaver = '7'

join_version = int(time.time() * 1000 + random.randint(1, 10))
mine_version = int(time.time() * 1000 + random.randint(1, 10))
search_version = int(time.time() * 1000 + random.randint(1, 10))
task_version = int(time.time() * 1000 + random.randint(1, 10))
theme_version = int(time.time() * 1000 + random.randint(1, 10))
top_version = int(time.time() * 1000 + random.randint(1, 10))
undisturb_version = int(time.time() * 1000 + random.randint(1, 10))
random_str = int(time.time() * 1000 + random.randint(1, 10))

# 获取当前日期和时间
formatted_date = datetime.datetime.now().strftime('%Y%m%d')
water_15_random_str = ''.join(random.choices('0123456789', k=15))
watermark_version = f'{formatted_date}{water_15_random_str}'
print(f'watermark version: {watermark_version}')
sign_formatted_date = datetime.datetime.now().strftime('%Y-%m-%d')


def get_EM_JSESSIONID():
    headers = {
        'access_token': f'{access_token}',
        'Cookie': f'languageidweaver={languageidweaver}; loginidweaver={loginidweaver}',
        'Accept': '*/*',
        'emdeviceid': f'{emdeviceid}',
        'emaccesstk': f'{emaccesstk}',
        'Connection': 'keep-alive',
        'Accept-Language': 'zh-Hans-CN;q=1',
        'device_type': '1',
        'Accept-Encoding': 'gzip, deflate',
        'Content-Type': 'application/json; charset=utf-8',
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 15_4_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Qiyuesuo/physicalSDK/E-Mobile7/7.1.3.2024111502',
        'Connection': 'keep-alive',
        'Timezone': 'GMT+8',
        'emclienttag': 'iphone7',
        'adpn': 'com.weaver.emobile7'
    }

    t = time.time()
    emtraceid = round(t + 31, 6)
    expression_version = int(t * 1000)

    url = f"http://oa.breton.top:8999/emp/api/msg/gettoken?emtraceid={emtraceid}&userid=536&expression_version={expression_version}&sensitive_version=1732719886144"

    response = requests.get(url=url, headers=headers)
    cookies = response.cookies
    EM_JSESSIONID = cookies['EM_JSESSIONID']
    print(f'EM_JSESSIONID: {EM_JSESSIONID}')
    return EM_JSESSIONID


def passport_getinit():
    headers = {
        'access_token': f'{access_token}',
        'Cookie': f'languageidweaver={languageidweaver}; loginidweaver={loginidweaver}',
        'Accept': '*/*',
        'emdeviceid': f'{emdeviceid}',
        'emaccesstk': f'{emaccesstk}',
        'Connection': 'keep-alive',
        'Accept-Language': 'zh-Hans-CN;q=1',
        'device_type': '1',
        'Accept-Encoding': 'gzip, deflate',
        'Content-Type': 'application/json; charset=utf-8',
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 15_4_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Qiyuesuo/physicalSDK/E-Mobile7/7.1.3.2024111502',
        'Connection': 'keep-alive',
        'Timezone': 'GMT+8',
        'emclienttag': 'iphone7',
        'adpn': 'com.weaver.emobile7'
    }
    payload = None

    url = f"http://oa.breton.top:8999/emp/api/passport/getinit?client_type=2&device_type=1&extend_version=1732719883512&isNewSignTask=1&ismsg=0&isremote=0&isuser=1&join_version={join_version}&mine_version={mine_version}&msgmenu_version=1732719886453&push_device_type=101&push_token=&search_version={search_version}&task_version={task_version}&theme_version={theme_version}&top_version={theme_version}&undisturb_version={undisturb_version}&watermark_version={watermark_version}"

    response0 = requests.get(url, headers=headers, data=payload)


def alive(EM_JSESSIONID):
    headers = {
        'access_token': f'{access_token}',
        'Cookie': f'EM_JSESSIONID={EM_JSESSIONID}; languageidweaver={languageidweaver}; loginidweaver={loginidweaver}',
        'Accept': '*/*',
        'emdeviceid': f'{emdeviceid}',
        'emaccesstk': f'{emaccesstk}',
        'Connection': 'keep-alive',
        'Accept-Language': 'zh-Hans-CN;q=1',
        'device_type': '1',
        'Accept-Encoding': 'gzip, deflate',
        'Content-Type': 'application/json; charset=utf-8',
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 15_4_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Qiyuesuo/physicalSDK/E-Mobile7/7.1.3.2024111502',
        'Connection': 'keep-alive',
        'Timezone': 'GMT+8',
        'emclienttag': 'iphone7',
        'adpn': 'com.weaver.emobile7'
    }

    response0 = requests.get("http://oa.breton.top:8999/emp/api/passport/alive", headers=headers)
    print(response0.text)


def get_ecology_JSessionid(EM_JSESSIONID):
    headers = {
        'emheaderuserid': '536',
        'adpn': 'com.weaver.emobile7',
        'Accept': '*/*',
        'emdeviceid': f'{emdeviceid}',
        'emaccesstk': f'{emaccesstk}',
        'Cookie': f'EM_JSESSIONID={EM_JSESSIONID}; languageidweaver={languageidweaver}; loginidweaver={loginidweaver}',
        'emheadercode': f'{emheadercode}',
        'Connection': 'keep-alive',
        'Accept-Language': 'zh-Hans-CN;q=1',
        'device_type': '1',
        'Accept-Encoding': 'gzip, deflate',
        'Content-Type': 'application/json; charset=utf-8',
        'Content-Length': '475',
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 15_4_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Qiyuesuo/physicalSDK/E-Mobile7/7.1.3.2024111502',
        'Connection': 'keep-alive',
        'Timezone': 'GMT+8',
        'access_token': f'{access_token}',
        'emclienttag': 'iphone7'
    }

    data = {
        "push_device_type": "101",
        "msgmenu_version": "1732719886453",
        "client_type": 2,
        "isNewSignTask": True,
        "watermark_version": f"{watermark_version}",
        "join_version": f"{join_version}",
        "isremote": "0",
        "extend_version": "1732719883512",
        "undisturb_version": f"{undisturb_version}",
        "mine_version": f"{mine_version}",
        "device_type": "1",
        "task_version": f"{task_version}",
        "ismsg": "0",
        "isuser": "1",
        "push_token": "",
        "theme_version": f"{theme_version}",
        "search_version": f"{search_version}",
        "top_version": f"{top_version}",
    }

    url = "http://oa.breton.top/api/hrm/login/isQysLoginOpen"
    response = requests.post(url=url, headers=headers, data=json.dumps(data))

    cookies = response.cookies
    ecology_JSessionid = cookies['ecology_JSessionid']
    print(f'get_ecology_JSessionid: {ecology_JSessionid}')
    return ecology_JSessionid

def sign(EM_JSESSIONID, ecology_JSESSIONID, origin_address, longitude, latitude):
    headers = {
        'Accept': '*/*',
        'Connection': 'keep-alive',
        'X-Requested-With': 'XMLHttpRequest',
        'Accept-Language': 'zh-CN,zh-Hans;q=0.9',
        'Accept-Encoding': 'gzip, deflate',
        'Content-Type': 'application/x-www-form-urlencoded; charset=utf-8',
        'Origin': 'http://oa.breton.top',
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 15_4_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Qiyuesuo/physicalSDK/E-Mobile7/7.1.3.2024111502 NetType/Wifi Language/zh',
        'Connection': 'keep-alive',
        'Referer': 'http://oa.breton.top/spa/hrm/static4mobile/index.html?needPosition=1',
        'Content-Length': '1093',
        'Cookie': f'JSESSIONID={ecology_JSESSIONID}; ecology_JSessionid={ecology_JSESSIONID}; languageidweaver={languageidweaver}; loginidweaver={loginidweaver}; EM_JSESSIONID={EM_JSESSIONID}'
    }

    address = urllib.parse.quote(origin_address)
    a = random.randint(1,9)/100000000000000
    longitude = longitude + a

    a = random.randint(1,9)/100000000000000
    latitude = latitude + a

    origin_signSection = f'{sign_formatted_date} 00:01:00#{sign_formatted_date} 23:59:59'
    signSection = urllib.parse.quote(origin_signSection)

    origin_deviceInfo = '{"clientType":2,"clientFont":"2","clientModel":"iPhone","clientVersion":"7.1.3.2024111502","clientLang":"zh","osVersion":"15.4.1","deviceId":"b6ce2892-9667-4f51-b50e-3c68420bc5c1","networkType":"Wifi","SSID":"CU_6R4P_5G","BSSID":"B0:97:38:5A:B9:99","isDark":false,"secondsFromGMT":28800,"errCode":0,"clientTheme":"#393F9D","errMsg":"getClientInfo:ok"}'
    deviceInfo = urllib.parse.quote(origin_deviceInfo)

    gen_payload = f'remark=%0A&address={address}&longitude={longitude}&latitude={latitude}&fileids=&signSection={signSection}&outsidesign=1&deviceInfo={deviceInfo}&browser=EMobile&_ec_ismobile=true&_ec_browser=EMobile&_ec_browserVersion=7.1.3.2024111502&_ec_os=iOS&_ec_osVersion=15.4.1&ismobile=1&'

    url = "http://oa.breton.top/api/hrm/kq/attendanceButton/punchOutButton"
    # response = requests.post(url=url, headers=headers, data=gen_payload)
    response = requests.request("POST", "http://oa.breton.top/api/hrm/kq/attendanceButton/punchOutButton",
                                headers=headers, data=gen_payload)

    print(response.text)

def joinlist(EM_JSESSIONID,ecology_JSESSIONID):
    headers = {
        'emheaderuserid': '536',
        'adpn': 'com.weaver.emobile7',
        'Accept': '*/*',
        'emdeviceid': f'{emdeviceid}',
        'emaccesstk': f'{emaccesstk}',
        'Cookie': f'ecology_JSessionid={ecology_JSESSIONID}; EM_JSESSIONID={EM_JSESSIONID}; languageidweaver={languageidweaver}; loginidweaver={loginidweaver}',
        'emheadercode': f'{emheadercode}',
        'Connection': 'keep-alive',
        'Accept-Language': 'zh-Hans-CN;q=1',
        'device_type': '1',
        'Accept-Encoding': 'gzip, deflate',
        'Content-Type': 'application/json; charset=utf-8',
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 15_4_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Qiyuesuo/physicalSDK/E-Mobile7/7.1.3.2024111502',
        'Connection': 'keep-alive',
        'Timezone': 'GMT+8',
        'access_token': f'{access_token}',
        'emclienttag': 'iphone7'}
    payload = None

    response = requests.request("GET", "http://oa.breton.top:8999/emp/api/tenant/joinlist", headers=headers,
                                 data=payload)
    res = json.loads(response.text)
    corpid = res['tenantlist'][0]['corpid']
    print(f'corpid={corpid}')
    return corpid

def client_get(EM_JSESSIONID,ecology_JSESSIONID,corpid):
    headers = {
        'emheaderuserid': '536',
        'adpn': 'com.weaver.emobile7',
        'Accept': '*/*',
        'emdeviceid': f'{emdeviceid}',
        'emaccesstk': f'{emaccesstk}',
        'Cookie': f'ecology_JSessionid={ecology_JSESSIONID}; EM_JSESSIONID={EM_JSESSIONID}; languageidweaver={languageidweaver}; loginidweaver={loginidweaver}',
        'emheadercode': f'{emheadercode}',
        'Connection': 'keep-alive',
        'Accept-Language': 'zh-Hans-CN;q=1',
        'device_type': '1',
        'Accept-Encoding': 'gzip, deflate',
        'Content-Type': 'application/json; charset=utf-8',
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 15_4_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Qiyuesuo/physicalSDK/E-Mobile7/7.1.3.2024111502',
        'Connection': 'keep-alive',
        'Timezone': 'GMT+8',
        'access_token': f'{access_token}',
        'emclienttag': 'iphone7'}
    payload = None

    response = requests.request("GET",
                                 f"http://oa.breton.top:8999/emp/api/workbench/client/get?client_type=2&corpid={corpid}",
                                 headers=headers, data=payload)

    res = json.loads(response.text)
    outsysid = res['agent']['associate_outsysid']
    print(f'outsysid = {outsysid}')
    return outsysid


def link_home(EM_JSESSIONID,ecology_JSESSIONID,corpid):

    headers = {
        'emheaderuserid': '536',
        'adpn': 'com.weaver.emobile7',
        'Accept': '*/*',
        'emdeviceid': f'{emdeviceid}',
        'emaccesstk': f'{emaccesstk}',
        'Cookie': f'ecology_JSessionid={ecology_JSESSIONID}; EM_JSESSIONID={EM_JSESSIONID}; languageidweaver={languageidweaver}; loginidweaver={loginidweaver}',
        'emheadercode': f'{emheadercode}',
        'Connection': 'keep-alive',
        'Accept-Language': 'zh-Hans-CN;q=1',
        'device_type': '1',
        'Accept-Encoding': 'gzip, deflate',
        'Content-Type': 'application/json; charset=utf-8',
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 15_4_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Qiyuesuo/physicalSDK/E-Mobile7/7.1.3.2024111502',
        'Connection': 'keep-alive',
        'Timezone': 'GMT+8',
        'access_token': f'{access_token}',
        'emclienttag': 'iphone7'
    }
    payload = None

    response = requests.request("GET",
                                 f"http://oa.breton.top:8999/emp/api/agent/client/link/home?agentid=1&corpid={corpid}&em_client_type=2",
                                 headers=headers, data=payload)

    res = json.loads(response.text)
    em_auth_code = res['toheaders'][0]['headervalue']
    print(f'em_auth_code={em_auth_code}')
    return em_auth_code


def em_auth_id(EM_JSESSIONID,ecology_JSESSIONID,corpid,em_auth_code,outsysid):
    import requests

    headers = {
        'Content-Type': 'application/x-www-form-urlencoded; charset=utf-8',
        'Cookie': f'ecology_JSessionid={ecology_JSESSIONID}; EM_JSESSIONID={EM_JSESSIONID}; languageidweaver={languageidweaver}; loginidweaver={loginidweaver}',
        'Connection': 'keep-alive',
        'Connection': 'keep-alive',
        'Accept': '*/*',
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 15_4_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Qiyuesuo/physicalSDK/E-Mobile7/7.1.3.2024111502 NetType/Wifi Language/zh',
        'Referer': f'http://oa.breton.top/spa/em/mobile.html?em_auth_userid=536&outsysid={outsysid}&em_client_lang=zh&em_client_type=mobile&em_auth_code={em_auth_code}',
        'Accept-Language': 'zh-CN,zh-Hans;q=0.9',
        'Accept-Encoding': 'gzip, deflate'
    }
    payload = None

    response0 = requests.request("GET",
                                 f"http://oa.breton.top/api/ec/dev/app/test?em_auth_userid=536&outsysid={outsysid}&em_client_lang=zh&em_client_type=mobile&em_auth_code={em_auth_code}&timeZoneOffset=-480&_ec_ismobile=true&_ec_browser=&_ec_browserVersion=&_ec_os=&_ec_osVersion=&ismobile=1&wm_test_accesskey=ddsssuau&&__random__={random_str}",
                                 headers=headers, data=payload)

def sleep_random_time(min,max):
    time.sleep(random.randint(min, max))

def a():
    EM_JSESSIONID = get_EM_JSESSIONID()
    sleep_random_time(1,3)

    passport_getinit()
    sleep_random_time(1,3)

    sleep_random_time(1,3)

    alive(EM_JSESSIONID)
    sleep_random_time(1,3)

    ecology_JSESSIONID = get_ecology_JSessionid(EM_JSESSIONID)
    sleep_random_time(1,3)

    corpid = joinlist(EM_JSESSIONID,ecology_JSESSIONID)
    sleep_random_time(1,3)

    outsysid = client_get(EM_JSESSIONID,ecology_JSESSIONID,corpid)
    sleep_random_time(1,3)

    em_auth_code = link_home(EM_JSESSIONID,ecology_JSESSIONID,corpid)
    sleep_random_time(1,3)

    em_auth_id(EM_JSESSIONID,ecology_JSESSIONID,corpid,em_auth_code,outsysid)
    sleep_random_time(1,3)

    sleep_random_time(5,15)
    origin_address = random.choice([origin_address1, origin_address2])
    sign(EM_JSESSIONID, ecology_JSESSIONID,origin_address, longitude, latitude)
    print('------打卡结束------')

# def a():
#     """需要触发的目标函数"""
#     print(f"{datetime.datetime.now()} - 函数a被调用")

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

# def main_loop():
# # if __name__ == "__main__":
#     """主循环逻辑"""
#     last_check_date = None
#     morning_trigger = None
#     evening_trigger = None
#     morning_called = False
#     evening_called = False

#     while True:
#         now = datetime.datetime.now()
#         current_time = now.time()
#         today = now.date()

#         # 每日初始化
#         if today != last_check_date:
#             last_check_date = today
#             morning_trigger = generate_random_time(8, 30, 8, 50).time()
#             evening_trigger = generate_random_time(20, 20, 21, 30).time()
#             # morning_trigger = generate_random_time(23, 36, 23, 40).time()
#             # evening_trigger = generate_random_time(23, 41, 23, 45).time()
#             morning_called = False
#             evening_called = False
#             print(f"{now} - 今日触发时间：上午 {morning_trigger}，下午 {evening_trigger}")

#         # 检查触发条件
#         if TRIGGER_ON_HOLIDAY or not is_holiday_today():
#             # 上午触发检查
#             if not morning_called and current_time >= morning_trigger:
#                 a()
#                 morning_called = True
            
#             # 下午触发检查
#             if not evening_called and current_time >= evening_trigger:
#                 a()
#                 evening_called = True
        
#         # 降低CPU占用
#         time.sleep(10)

def main_loop():
    """主循环逻辑"""
    last_check_date = None
    morning_trigger = None
    evening_trigger = None
    morning_called = False
    evening_called = False

    start_date = datetime.date(2025, 7, 16)
    end_date = datetime.date(2025, 7, 18)

    while True:
        now = datetime.datetime.now()
        current_time = now.time()
        today = now.date()

        # 如果已经超过 7月18日，则退出循环
        if today > end_date:
            print(f"{now} - 已超过指定日期范围，程序退出。")
            break

        # 如果还没到开始日期，等待一天
        if today < start_date:
            print(f"{now} - 当前日期尚未到达开始日期 {start_date}，等待中...")
            time.sleep(86400)  # 睡眠一整天（86400秒）
            continue

        # 在目标日期范围内才执行任务
        if today != last_check_date:
            last_check_date = today
            morning_trigger = generate_random_time(8, 30, 8, 50).time()
            evening_trigger = generate_random_time(20, 20, 21, 30).time()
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