# -*- coding:utf-8 -*-
from selenium import webdriver
from testfunctions import *

manual_segment_name = raw_input("계정을 모두 삭제할 세그먼트명을 입력하세요: ")

#설치된 크롬드라이버의 경로를 추가하여 객체를 생성합니다.
driver = webdriver.Chrome('{chrome_web_driver_path}')

#driver.get('http://username:password@example.com') 형태로 마이크로 어드민의 인증을 통과합니다.
driver.get('{admin_url}'+manual_segment_name)

if (driver.find_elements_by_class_name('btn-delete')):
        expireBtns = driver.find_elements_by_class_name('btn-delete')
        for i in range(len(expireBtns)):
            Object_Click(Search_Element(driver, 'class_name', 'btn-delete'))
else:
    print('해당 세그먼트에서는 삭제버튼(delete)을 찾을수 없습니다.')

#웹드라이버 종료
driver.close()
