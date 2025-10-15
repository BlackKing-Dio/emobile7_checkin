import requests,time,datetime
from random import randint
from chinese_calendar import is_workday

JSessionid = "aaaQOgv1lnS9360rVaVtz"

def sb(a):
    url = 'http://oa.breton.top/api/hrm/kq/attendanceButton/punchButton'
    ## 每次发送需要确保"Cookie"的值是手机上最新的，可以用fiddler抓包获取，另外"Content-Length"字段的值也会在cookie更新后改变
    headers = {
    "Host": "oa.breton.top",
    "Connection": "keep-alive",
    "Content-Length": "1420",
    "User-Agent": "Mozilla/5.0 (Linux; Android 13; RMO-AN00 Build/HONORRMO-AN00; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/99.0.4844.88 Mobile Safari/537.36 E-Mobile7/7.0.54.20230516 Language/zh Qiyuesuo/physicalSDK",
    "X-Requested-With": "XMLHttpRequest",
    "Content-Type": "application/x-www-form-urlencoded; charset=utf-8",
    "Accept": "*/*",
    "Origin": "http://oa.breton.top",
    "Referer": "http://oa.breton.top/spa/hrm/static4mobile/index.html?needPosition=1",
    "Accept-Encoding": "gzip, deflate",
    "Accept-Language": "zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7",
    "Cookie": "ecology_JSessionid="+JSessionid+"; loginidweaver=318; languageidweaver=7; JSESSIONID="+JSessionid
    }
    body = {
        "date":"2023-06-26",
        "isfirstsign":"1",
        "belongtime":"09:01",
        "type":"on",
        "canSignTime":"00:01",
        "across":"0",
        "belongdate":a.split()[0],
        "datetime":a.split()[0]+" 09:01:00",
        "min":"540",
        "signSectionEndTime":"",
        "islastsign":"1",
        "signSectionTime":a.split()[0]+" 00:01:00",
        "isYellow":"0",
        "isPunchOpen":"1",
        "isacross":"0",
        "pre":"0",
        "signSection":a.split()[0]+" 00:01:00#"+a.split()[0]+" 23:59:59",
        "active":"1",
        "needSign":"1",
        "workmins":"479",
        "min_next":"-1",
        "serialid":"1",
        "signAcross":"0",
        "signAcross_next":"0",
        "time":"09:01",
        "longitude":"121.390613",
        "latitude":"31.076917",
        "position":"上海市闵行区申南路168号春光88产业园",
        "locationid":"16",
        "locationshowaddress":"",
        "sid":"Breton-AD",
        "mac":"18:f2:2c:43:9d:0f",
        "deviceId":"31f1b1cdcf1c466c",
        "deviceInfo":'{"errCode":0,"errMsg":"getClientInfo:ok","clientType":"3","clientVersion":"7.0.54.20230516","deviceId":"31f1b1cdcf1c466c","osVersion":33,"clientModel":"HONOR,RMO-AN00","clientFont":"1","clientTheme":"#393F9D","clientLang":"zh","networkType":"wifi","BSSID":"18:f2:2c:43:9d:0f","SSID":"Breton-AD"}',
        "browser":"EMobile",
        "_ec_ismobile":"true",
        "_ec_browser":"EMobile",
        "_ec_browserVersion":"7.0.54.20230516",
        "_ec_os":"Android",
        "_ec_osVersion":"13",
        "ismobile":"1"
    }
    res = requests.post(url,data=body,headers=headers)
    print(res.text)


def xb(a):
    url = 'http://oa.breton.top/api/hrm/kq/attendanceButton/punchButton'
    ## 每次发送需要确保"Cookie"的值是手机上最新的，可以用fiddler抓包获取，另外"Content-Length"字段的值也会在cookie更新后改变
    headers = {
        "Host": "oa.breton.top",
        "Connection": "keep-alive",
        "Content-Length": "1420",
        "User-Agent": "Mozilla/5.0 (Linux; Android 13; RMO-AN00 Build/HONORRMO-AN00; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/99.0.4844.88 Mobile Safari/537.36 E-Mobile7/7.0.54.20230516 Language/zh Qiyuesuo/physicalSDK",
        "X-Requested-With": "XMLHttpRequest",
        "Content-Type": "application/x-www-form-urlencoded; charset=utf-8",
        "Accept": "*/*",
        "Origin": "http://oa.breton.top",
        "Referer": "http://oa.breton.top/spa/hrm/static4mobile/index.html?needPosition=1",
        "Accept-Encoding": "gzip, deflate",
        "Accept-Language": "zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7",
        "Cookie": "ecology_JSessionid="+JSessionid+"; loginidweaver=318; languageidweaver=7; JSESSIONID="+JSessionid
    }
    body={
        "date":"2023-06-26",
        "belongtime":"18:00",
        "type":"off",
        "canSignTime":"23:59",
        "across":"0",
        "belongdate":a.split()[0],
        "datetime":a.split()[0]+" 18:00:00",
        "min":"359",
        "islastsign":"1",
        "signSectionTime":a.split()[0]+" 23:59:59",
        "signSectionBeginTime":"",
        "isYellow":"0",
        "isPunchOpen":"1",
        "isacross":"0",
        "pre":"0",
        "signTime":a.split()[1],
        "signSection":a.split()[0]+" 00:01:00#"+a.split()[0]+" 23:59:59",
        "signbelongspan":"今天",
        "active":"1",
        "needSign":"1",
        "workmins":"479",
        "signbelong":"今天",
        "reSign":"1",
        "min_next":"-1",
        "serialid":"1",
        "signAcross":"0",
        "signAcross_next":"0",
        "time":"18:00",
        "position":"上海市闵行区申南路168号春光88产业园",
        "longitude":"121.390613",
        "latitude":"31.076917",
        "locationid":"16",
        "locationshowaddress":"",
        "sid":"Breton-AD",
        "mac":"18:f2:2c:43:9d:0f",
        "deviceId":"31f1b1cdcf1c466c",
        "deviceInfo":'{"errCode":0,"errMsg":"getClientInfo:ok","clientType":"3","clientVersion":"7.0.54.20230516","deviceId":"31f1b1cdcf1c466c","osVersion":33,"clientModel":"HONOR,RMO-AN00","clientFont":"1","clientTheme":"#393F9D","clientLang":"zh","networkType":"wifi","BSSID":"18:f2:2c:43:9d:0f","SSID":"Breton-AD"}',
        "browser":"EMobile",
        "_ec_ismobile":"true",
        "_ec_browser":"EMobile",
        "_ec_browserVersion":"7.0.54.20230516",
        "_ec_os":"Android",
        "_ec_osVersion":"13",
        "ismobile":"1"
    }

    res = requests.post(url,data=body,headers=headers)
    print(res.text)


## 自动定时
# t_s = "08:" + str(randint(44,55)) + ":" + str(randint(11,59))
# t_e = "18:" + str(randint(27,58)) + ":" + str(randint(11,59))
# print("sb:",t_s)
# print("xb:",t_e)

# while True:
#     a = time.strftime('%Y-%m-%d %H:%M:%S',time.localtime())

#     ## 每天6点随机刷新当天打卡时间
#     if a.split()[1] == "06:00:00":
#         t_s = "08:" + str(randint(44,55)) + ":" + str(randint(11,59))
#         t_e = "18:" + str(randint(27,58)) + ":" + str(randint(11,59))
#         print("sb:",t_s)
#         print("xb:",t_e)
#     if a.split()[1] == t_s:
#         date = datetime.datetime.now().date()
#         if is_workday(date):
#             print("工作日")
#             sb(a)
#             print(t_s,"sb")
#         else:
#             print("休息日")
#     else:
#         pass

#     if a.split()[1] == t_e:
#         date = datetime.datetime.now().date()
#         if is_workday(date):
#             print("工作日")
#             xb(a)
#             print(t_e,"xb")
#         else:
#             print("休息日")
#     else:
#         pass
    
#     time.sleep(1)


## 直接sb
# a = time.strftime('%Y-%m-%d %H:%M:%S',time.localtime())
# sb(a)
## 直接xb
a = time.strftime('%Y-%m-%d %H:%M:%S',time.localtime())
xb(a)