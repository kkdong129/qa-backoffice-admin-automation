# -*- coding:utf-8 -*- #
'''
import testfunctions
testfuctions.py
테스트 진행에 사용하는 함수들입니다.
'''
from appium import webdriver as appium_webdriver
from selenium import webdriver as selenium_webdriver
import os
import time
import base64
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

#전달받은 element를 검색합니다. (단일의 element)
def Search_Element(obj, element_attribute, element_attribute_value):
	obj.implicitly_wait(10)
	if (element_attribute == 'link_text'):
		obj = obj.find_element_by_link_text(element_attribute_value)
		return obj
	elif (element_attribute == 'class_name'):
		obj = obj.find_element_by_class_name(element_attribute_value)
		return obj
	elif (element_attribute == 'name'):
		obj = obj.find_element_by_name(element_attribute_value)
		return obj
	elif (element_attribute == 'xpath'):
		obj = obj.find_element_by_xpath(element_attribute_value)
		return obj
	elif (element_attribute == 'id'):
		obj = obj.find_element_by_id(element_attribute_value)
		return obj
	else:
		print('검색에 필요한 Element 유형(%s)을 찾지 못했습니다.' %element_attribute)
		return None

def Search_Element_Wait(obj, element_attribute, element_attribute_value, wait=60):
	#검색에 필요한 대기시간을 설정하는 변수 (기본값 60초)
	waiting = WebDriverWait(obj, wait)

	if (element_attribute == 'link_text'):
		obj = waiting.until(EC.element_to_be_clickable((By.LINK_TEXT, element_attribute_value)))
		return obj
	elif (element_attribute == 'class_name'):
		obj = waiting.until(EC.element_to_be_clickable((By.CLASS_NAME, element_attribute_value)))
		return obj
	elif (element_attribute == 'name'):
		obj = waiting.until(EC.element_to_be_clickable((By.NAME, element_attribute_value)))
		return obj
	elif (element_attribute == 'xpath'):
		obj = waiting.until(EC.element_to_be_clickable((By.XPATH, element_attribute_value)))
		return obj
	elif (element_attribute == 'id'):
		obj = waiting.until(EC.element_to_be_clickable((By.ID, element_attribute_value)))
		return obj
	else:
		print('일정시간동안 대기해봤지만, 검색에 필요한 Element 유형(%s)을 찾지 못했습니다.' %element_attribute)
		return None

#전달받은 object의 위치에 input_info를 입력합니다.
def Object_SendKeys(obj, input_info):
    if (obj != None):
        obj.send_keys(input_info)
    else:
        print('해당 영역에 키를 입력하지못했습니다.')

def Object_Click(obj):
    if (obj != None):
          obj.click()
    else:
        print('해당 요소를 클릭하지못했습니다.')

def Object_Submit(obj):
    if (obj != None):
          obj.submit()
    else:
        print('해당 요소를 클릭하지못했습니다.')

#연결된 디바이스의 UDID를 반환합니다.
def Connect_Device():
    result = os.popen('adb get-serialno').read()
    result = result.rstrip('\n')
    return result

#스와이프 동작을 수행합니다. 호출전에 driver.get_window_size()로 반환된 dictionary가 필요합니다.
def Swipe(obj, dic, direction, duration=500):
    if direction == 'Up':
        sx = (dic['width']*0.5)
        sy = (dic['height']*0.3)
        ex = (dic['width']*0.5)
        ey = (dic['height']*0.7)
        obj.swipe(sx, sy, ex, ey, duration)
    elif direction == 'Down':
        sx = (dic['width']*0.5)
        sy = (dic['height']*0.7)
        ex = (dic['width']*0.5)
        ey = (dic['height']*0.3)
        obj.swipe(sx, sy, ex, ey, duration)
    elif direction == 'Right':
        sx = (dic['width']*0.7)
        sy = (dic['height']*0.5)
        ex = (dic['width']*0.3)
        ey = (dic['height']*0.5)
        obj.swipe(sx, sy, ex, ey, duration)
    elif direction == 'Left':
        sx = (dic['width']*0.3)
        sy = (dic['height']*0.5)
        ex = (dic['width']*0.7)
        ey = (dic['height']*0.5)
        obj.swipe(sx, sy, ex, ey, duration)
    else:
        print('No direction or some problems')

#결과값이 참이 아닐 경우 녹화파일 생성 *engineering mode에 캡처,녹화가능 체크되있어야함
def Screen_Recoring(obj, video_name, status):
	if (status == 'start'):
		obj.start_recording_screen()
	elif (status == 'end'):
		video_rawdata = obj.stop_recording_screen()
		video_name = video_name + time.strftime("_%Y%m%d_%H%M%S")
		filepath = os.path.join('/Users/damon/Desktop/Test_Records', video_name+'.mp4')

		with open(filepath,"wb") as fd:
			fd.write(base64.b64decode(video_rawdata))
