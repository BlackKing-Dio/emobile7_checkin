import requests,time,datetime
from random import randint
from chinese_calendar import is_workday
import json
import random
# JSessionid = "aaaoUiz2osAc-fkOaEI8y"

ecology_JSessionid = 'aaavBOGiG1yQI6JSWaVtz'
languageidweaver = '318'
loginidweaver = '7'
emdeviceid = '99a82874-0b87-40ee-9975-9567b7ae146c'
emheadercode = '960a8afd74eb52270f6f65d5cc52003b'

def get_EM_JSESSIONID(ecology_JSessionid):
    random_str = int(time.time() * 1000 + random.randint(1, 10))
    url = f"http://oa.breton.top:8999/spa/portal/static4mobilelogin/index.html?{random_str}"
    headers = {
        'Accept': '*/*',
        'Cookie': 'ecology_JSessionid={ecology_JSessionid}',
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Qiyuesuo/physicalSDK/E-Mobile7/7.1.4.20241223 NetType/Wifi Language/zh',
        'Accept-Language': 'en-SG,en-GB;q=0.9,en;q=0.8',
        'Referer': 'http://oa.breton.top/',
        'Accept-Encoding': 'gzip, deflate',
        'Connection': 'keep-alive',
    }
    response = requests.get(url=url, headers=headers)
    set_cookie = response.headers['Set-Cookie']
    EM_JSESSIONID = set_cookie.split(';')[0].split('=')[1]
    print(f'EM_JSESSIONID: {EM_JSESSIONID}')
    return EM_JSESSIONID

def get_sso_token(ecology_JSessionid,EM_JSESSIONID):
    ## headears
    headers = {
        'Content-Type': 'application/x-www-form-urlencoded; charset=utf-8',
        'Accept-Encoding': 'gzip, deflate',
        'Cookie': f'languageidweaver={languageidweaver}; loginidweaver={loginidweaver}; JSESSIONID={ecology_JSessionid}; ecology_JSessionid={ecology_JSessionid}; EM_JSESSIONID={EM_JSESSIONID}',
        'Accept': '*/*',
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Qiyuesuo/physicalSDK/E-Mobile7/7.1.4.20241223 NetType/Wifi Language/zh',
        'Referer': 'http://oa.breton.top/spa/portal/static4mobilelogin/index.html?1739243177173',
        'Accept-Language': 'en-SG,en-GB;q=0.9,en;q=0.8',
        'X-Requested-With': 'XMLHttpRequest',
        'Connection': 'keep-alive',
    }
    random_str = int(time.time() * 1000 + random.randint(1, 10))
    url = f'http://oa.breton.top/api/ec/dev/app/getSSOCode?_ec_ismobile=true&_ec_browser=EMobile&_ec_browserVersion=7.1.4.20241223&_ec_os=iOS&_ec_osVersion=18.3&ismobile=1&&__random__={random_str}'
    response = requests.get(url=url, headers=headers)
    print(response.json())
    sso_token = response.json()['keycode']
    print(f'sso_token: {sso_token}')


def get_access_token(ecology_JSessionid,EM_JSESSIONID,sso_token):
    url = f"http://oa.breton.top:8999/emp/passport/ssologin"
    # headers = {
    #     'emheaderuserid': '318',
    #     'adpn': 'com.weaver.emobile7',
    #     'Accept': '*/*',
    #     'emdeviceid': '{emdeviceid}',
    #     'emaccesstk': '',
    #     'Cookie': f'languageidweaver={languageidweaver}; loginidweaver={loginidweaver}; JSESSIONID={ecology_JSessionid}; ecology_JSessionid={ecology_JSessionid}; EM_JSESSIONID={EM_JSESSIONID}',
    #     'emheadercode': f'{emheadercode}',
    #     'Accept-Language': 'en-SG;q=1, ja-SG;q=0.9, zh-Hans-SG;q=0.8',
    #     'device_type': '1',
    #     'Accept-Encoding': 'gzip, deflate',
    #     'Content-Type': 'application/json; charset=utf-8',
    #     'Content-Length': '342',
    #     'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Qiyuesuo/physicalSDK/E-Mobile7/7.1.4.20241223',
    #     'Timezone': 'GMT+8',
    #     'access_token': '',
    #     'emclienttag': 'iphone7',
    #     'Connection': 'keep-alive',
    # }
    headers = {
        'Accept': '*/*',
        'Accept-Encoding': 'gzip, deflate',
        'Accept-Language': 'en-SG;q=1, ja-SG;q=0.9, zh-Hans-SG;q=0.8',
        'Content-Type': 'application/json; charset=utf-8',
        'Content-Length': '342',
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Qiyuesuo/physicalSDK/E-Mobile7/7.1.4.20241223',
        'Timezone': 'GMT+8',
        'Cookie': f'languageidweaver={languageidweaver}; loginidweaver={loginidweaver}; JSESSIONID={ecology_JSessionid}; ecology_JSessionid={ecology_JSessionid}; EM_JSESSIONID={EM_JSESSIONID}',
        'emclienttag': 'iphone7',
        'Connection': 'keep-alive'
    }
    data = {
        "cdata": "",
        "client_type": 2,
        "login_type": 1,
        "server_url": "http://oa.breton.top:8999",
        "client_version": "7.1.4.20241223",
        "client_model": "iPhone 14 Pro Max",
        "device_name": "iPhone",
        "tokentype": "",
        "ssokey": '{sso_token}',
        "device_id": '{emdeviceid}',
        "account": "",
        "os_version": "18.3",
        "lang_type": "zh"
    }
    response = requests.post(url=url, headers=headers, data=json.dumps(data))
    print(response.json())
    access_token = response.json()['access_token']
    print(f'access_token: {access_token}')
    return access_token

# aaaNNjTA3mXDX8RTVaVtz; EM_JSESSIONID=4E57550DB38BDD0549F373B4DDB06B89
# EM_JSESSIONID = get_EM_JSESSIONID(ecology_JSessionid)
# time.sleep(1)
# sso_token = get_sso_token(ecology_JSessionid,EM_JSESSIONID)
# time.sleep(1)
# access_token = get_access_token(ecology_JSessionid,EM_JSESSIONID,sso_token)

# headers = {
#     'Accept': '*/*',
#     'Accept-Encoding': 'gzip, deflate',
#     'Accept-Language': 'en-SG;q=1, ja-SG;q=0.9, zh-Hans-SG;q=0.8',
#     'Content-Type': 'application/json; charset=utf-8',
#     'Content-Length': '342',
#     'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Qiyuesuo/physicalSDK/E-Mobile7/7.1.4.20241223',
#     'Timezone': 'GMT+8',
#     'Cookie': '__randcode__=8ee912f2-3bde-489b-8fc9-54be3eec135a; languageidweaver=7; loginidweaver=318; JSESSIONID=aaavBOGiG1yQI6JSWaVtz; ecology_JSessionid=aaavBOGiG1yQI6JSWaVtz; EM_JSESSIONID=164D0CAB094DAD6CF8AF162AF127E120',
#     'emclienttag': 'iphone7',
#     'Connection': 'keep-alive'
# }
# data = {
#     "cdata": "",
#     "client_type": 2,
#     "login_type": 1,
#     "server_url": "http://oa.breton.top:8999",
#     "client_version": "7.1.4.20241223",
#     "client_model": "iPhone 14 Pro Max",
#     "device_name": "iPhone",
#     "tokentype": "",
#     "ssokey": '838803ae-a8ec-4c12-b460-30d67178bddd',
#     "device_id": '99a82874-0b87-40ee-9975-9567b7ae146c',
#     "account": "",
#     "os_version": "18.3",
#     "lang_type": "zh"
# }

# url = f"http://oa.breton.top:8999/emp/passport/ssologin"
# response = requests.post(url=url, headers=headers, data=json.dumps(data))
# print(response.json())
# access_token = response.json()['access_token']
# print(f'access_token: {access_token}')