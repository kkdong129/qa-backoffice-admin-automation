# -*- coding:utf-8 -*-
import sys
from selenium import webdriver
from time import sleep
from selenium.common.exceptions import NoSuchElementException
from testfunctions import *

reportid = raw_input('테스트서버에서 신고한 계정의 유저아이디를 입력해주세요: ')
reportedid = raw_input('테스트서버에서 신고당한 계정의 유저아이디를 입력해주세요: ')

#설치된 크롬드라이버의 경로를 추가하여 객체를 생성합니다.
driver = webdriver.Chrome('{chrome_web_driver_path}')

driver.get('{admin_url}')
Object_SendKeys(Search_Element(driver, 'id', 'reportUserId'), reportid)
Object_SendKeys(Search_Element(driver, 'id', 'reportedUserId'), reportedid)
Object_Click(Search_Element(driver, 'class_name', 'input'))

if driver.find_elements_by_xpath('//*[@data-id]'):
    pass
else:
    print('신고기록이 없습니다.')
    driver.close()
    sys.exit(1)

reportid_list = driver.find_elements_by_xpath('//*[@data-id]')
last_report = reportid_list[-1]
last_report = last_report.text
last_report = last_report.split(' ')
last_report = list(map(str, last_report))

image_url =''
voice_url =''

image_url_search = '{image_report_url}'
voice_url_search = '{voice_report_url}'

for i in last_report:
    if image_url_search in i:
        image_url = i
    elif voice_url_search in i:
        voice_url = i
    else:
        pass

driver.execute_script("window.open('%s')" %image_url)
driver.execute_script("window.open('%s')" %voice_url)
