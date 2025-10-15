import os
import time
# adb = 'd://Microvirt//MEmu//adb.exe'
# MEmu = 'd://Microvirt//MEmu//MEmu.exe'

def startEM(adb):
    cmd = 'adb shell am start -n com.weaver.emobile7/weaver.fw.com.WelcomeActivity'
    os.popen(cmd)

def jieping(adb,out):
    jie = adb + ' shell /system/bin/screencap -p /sdcard/screenshot.png'
    copy = adb + ' pull /sdcard/screenshot.png ' + out
    os.popen(jie)
    time.sleep(1.5)
    os.popen(copy)
    time.sleep(1)

def back1(adb):
    cmd = adb +' shell input touchscreen tap 45 77'
    os.popen(cmd)

def back2(adb):
    cmd = adb +' shell input touchscreen tap 387 1132'
    os.popen(cmd)

def clock(x,y):
    cmd = adb +' shell input touchscreen tap ' +str(x)+' '+str(y)
    print(cmd)
    os.popen(cmd)
#jieping(adb)

def slider():
    cmd = adb +' shell input swipe 384 143 384 1200'
    os.popen(cmd)
#back2(adb)

adb shell am force-stop com.weaver.emobile7

## 工作台
adb shell input touchscreen tap 587 2332

adb shell input touchscreen tap 587 1822

adb shell input touchscreen tap 557 652