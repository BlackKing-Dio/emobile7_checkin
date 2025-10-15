## 关于手机 -> 版本号连点7下 -> 触发开发者选项
## 检查是否成功进入USB调试
adb devices

## 查看所有包名
adb shell pm list packages
## 通过关键字查询
adb shell pm list packages|grep 'bile'

## 获取主activity
adb shell dumpsys package com.weaver.emobile7

## fiddler

## wireshark
sudo add-apt-repository ppa:wireshark-dev/stable


## 抓包