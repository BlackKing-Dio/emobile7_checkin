import json
import random

import requests
import base64
import urllib
import time

# access_token 和 emaccesstk 同一个值，多半是token，是否可刷新保活？
# emdeviceid 设备id，每个设备一个值
access_token = 'df84a392cb1f7b1987c22c3e433fcc0e'
emaccesstk = 'df84a392cb1f7b1987c22c3e433fcc0e'
emdeviceid = 'b6ce2892-9667-4f51-b50e-3c68420bc5c1'

join_version = int(time.time() * 1000 + random.randint(1, 10))
mine_version = int(time.time() * 1000 + random.randint(1, 10))
search_version = int(time.time() * 1000 + random.randint(1, 10))
task_version = int(time.time() * 1000 + random.randint(1, 10))
theme_version = int(time.time() * 1000 + random.randint(1, 10))
top_version = int(time.time() * 1000 + random.randint(1, 10))
undisturb_version = int(time.time() * 1000 + random.randint(1, 10))
random_str = int(time.time() * 1000 + random.randint(1, 10))

watermark_version='20241213357905478445635'


def get_EM_JSESSIONID():
    headers = {
        'access_token': 'df84a392cb1f7b1987c22c3e433fcc0e',
        'Cookie': 'languageidweaver=7; loginidweaver=536',
        'Accept': '*/*',
        'emdeviceid': 'b6ce2892-9667-4f51-b50e-3c68420bc5c1',
        'emaccesstk': 'df84a392cb1f7b1987c22c3e433fcc0e',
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
        'access_token': 'df84a392cb1f7b1987c22c3e433fcc0e',
        'Cookie': 'languageidweaver=7; loginidweaver=536',
        'Accept': '*/*',
        'emdeviceid': 'b6ce2892-9667-4f51-b50e-3c68420bc5c1',
        'emaccesstk': 'df84a392cb1f7b1987c22c3e433fcc0e',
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
    print(response0.text)


def alive(EM_JSESSIONID):
    headers = {
        'access_token': 'df84a392cb1f7b1987c22c3e433fcc0e',
        'Cookie': f'EM_JSESSIONID={EM_JSESSIONID}; languageidweaver=7; loginidweaver=536',
        'Accept': '*/*',
        'emdeviceid': 'b6ce2892-9667-4f51-b50e-3c68420bc5c1',
        'emaccesstk': 'df84a392cb1f7b1987c22c3e433fcc0e',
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
        'emdeviceid': 'b6ce2892-9667-4f51-b50e-3c68420bc5c1',
        'emaccesstk': 'df84a392cb1f7b1987c22c3e433fcc0e',
        'Cookie': f'EM_JSESSIONID={EM_JSESSIONID}; languageidweaver=7; loginidweaver=536',
        'emheadercode': 'df84a392cb1f7b1987c22c3e433fcc0e',
        'Connection': 'keep-alive',
        'Accept-Language': 'zh-Hans-CN;q=1',
        'device_type': '1',
        'Accept-Encoding': 'gzip, deflate',
        'Content-Type': 'application/json; charset=utf-8',
        'Content-Length': '475',
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 15_4_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Qiyuesuo/physicalSDK/E-Mobile7/7.1.3.2024111502',
        'Connection': 'keep-alive',
        'Timezone': 'GMT+8',
        'access_token': 'df84a392cb1f7b1987c22c3e433fcc0e',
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




def sign(EM_JSESSIONID, ecology_JSESSIONID):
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
        'Cookie': f'JSESSIONID={ecology_JSESSIONID}; ecology_JSessionid={ecology_JSESSIONID}; languageidweaver=7; loginidweaver=536; EM_JSESSIONID={EM_JSESSIONID}'
    }

    origin_address = '中国昌吉回族自治州奇台县特变电工新疆天池能源有限责任公司'
    address = urllib.parse.quote(origin_address)

    longitude = 90.15349772135413
    latitude = 44.663675944010419

    origin_signSection = '2024-12-13 00:01:00#2024-12-13 23:59:59'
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
        'emdeviceid': 'b6ce2892-9667-4f51-b50e-3c68420bc5c1',
        'emaccesstk': 'df84a392cb1f7b1987c22c3e433fcc0e',
        'Cookie': f'ecology_JSessionid={ecology_JSESSIONID}; EM_JSESSIONID={EM_JSESSIONID}; languageidweaver=7; loginidweaver=536',
        'emheadercode': 'df84a392cb1f7b1987c22c3e433fcc0e',
        'Connection': 'keep-alive',
        'Accept-Language': 'zh-Hans-CN;q=1',
        'device_type': '1',
        'Accept-Encoding': 'gzip, deflate',
        'Content-Type': 'application/json; charset=utf-8',
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 15_4_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Qiyuesuo/physicalSDK/E-Mobile7/7.1.3.2024111502',
        'Connection': 'keep-alive',
        'Timezone': 'GMT+8',
        'access_token': 'df84a392cb1f7b1987c22c3e433fcc0e',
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
        'emdeviceid': 'b6ce2892-9667-4f51-b50e-3c68420bc5c1',
        'emaccesstk': 'df84a392cb1f7b1987c22c3e433fcc0e',
        'Cookie': f'ecology_JSessionid={ecology_JSESSIONID}; EM_JSESSIONID={EM_JSESSIONID}; languageidweaver=7; loginidweaver=536',
        'emheadercode': 'df84a392cb1f7b1987c22c3e433fcc0e',
        'Connection': 'keep-alive',
        'Accept-Language': 'zh-Hans-CN;q=1',
        'device_type': '1',
        'Accept-Encoding': 'gzip, deflate',
        'Content-Type': 'application/json; charset=utf-8',
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 15_4_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Qiyuesuo/physicalSDK/E-Mobile7/7.1.3.2024111502',
        'Connection': 'keep-alive',
        'Timezone': 'GMT+8',
        'access_token': 'df84a392cb1f7b1987c22c3e433fcc0e',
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
        'emdeviceid': 'b6ce2892-9667-4f51-b50e-3c68420bc5c1',
        'emaccesstk': 'df84a392cb1f7b1987c22c3e433fcc0e',
        'Cookie': f'ecology_JSessionid={ecology_JSESSIONID}; EM_JSESSIONID={EM_JSESSIONID}; languageidweaver=7; loginidweaver=536',
        'emheadercode': 'df84a392cb1f7b1987c22c3e433fcc0e',
        'Connection': 'keep-alive',
        'Accept-Language': 'zh-Hans-CN;q=1',
        'device_type': '1',
        'Accept-Encoding': 'gzip, deflate',
        'Content-Type': 'application/json; charset=utf-8',
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 15_4_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Qiyuesuo/physicalSDK/E-Mobile7/7.1.3.2024111502',
        'Connection': 'keep-alive',
        'Timezone': 'GMT+8',
        'access_token': 'df84a392cb1f7b1987c22c3e433fcc0e',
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


def em_auth_id(EM_JSESSIONID,ecology_JSESSIONID,corpid,em_auth_code):
    import requests

    headers = {
        'Content-Type': 'application/x-www-form-urlencoded; charset=utf-8',
        'Cookie': f'ecology_JSessionid={ecology_JSESSIONID}; EM_JSESSIONID={EM_JSESSIONID}; languageidweaver=7; loginidweaver=536',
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


if __name__ == '__main__':
    EM_JSESSIONID = get_EM_JSESSIONID()
    passport_getinit()
    alive(EM_JSESSIONID)
    ecology_JSESSIONID = get_ecology_JSessionid(EM_JSESSIONID)

    corpid = joinlist(EM_JSESSIONID,ecology_JSESSIONID)

    outsysid = client_get(EM_JSESSIONID,ecology_JSESSIONID,corpid)

    em_auth_code = link_home(EM_JSESSIONID,ecology_JSESSIONID,corpid)

    em_auth_id(EM_JSESSIONID,ecology_JSESSIONID,corpid,em_auth_code)

    sign(EM_JSESSIONID, ecology_JSESSIONID)
