# -*- coding:utf-8 -*-
from selenium import webdriver
from time import sleep
from selenium.common.exceptions import NoSuchElementException
from testfunctions import *

userid = raw_input('테스트서버 메뉴얼세그먼트를 조회할 계정의 유저아이디를 입력해주세요: ')

#설치된 크롬드라이버의 경로를 추가하여 객체를 생성합니다.
driver = webdriver.Chrome('{chrome_web_driver_path}')

#계정을 검색할 세그먼트 목록입니다.
manual_segment_list = [
"{test_user_segment}",
"{kr_user_segment}",
"{jp_user_segment}",
"{us_user_segment}"
]

#계정을 검색하지않는 메뉴얼 세그먼트 제외 목록입니다.
except_list = [
"{all_user_segment}",
"{abuse_user_segment}"
]

for i in range(len(manual_segment_list)):
    #driver.get('http://username:password@example.com') 형태로 마이크로 어드민의 인증을 통과합니다.
    driver.get('{admin_url}'+manual_segment_list[i])
    try:
        search_id = Search_Element(driver, 'xpath', '//*[@data-id=%s]' %userid)
        print('%s에서 설정한 계정(%s)을 찾았습니다.' %(manual_segment_list[i],userid))
        #세그먼트에서 찾아낸 계정을 삭제합니다.
        #Object_Click(Search_Element(search_id, 'class_name', 'btn-delete'))
        #print('%s에서 설정한 계정(%s)을 삭제했습니다.' %(manual_segment_list[i],userid))
    except NoSuchElementException:
        pass
        #print('manual segment %s에는 설정한 계정(%s)이 없습니다.' %(manual_segment_list[i],userid))
print('총 %d개의 메뉴얼 세그먼트에서 검색을 끝냈습니다.' %(len(manual_segment_list)))
print('아래 메뉴얼 세그먼트 %d개는 검색에서 제외하였습니다.' %(len(except_list)))
for i in range(len(except_list)):
    print(except_list[i])

#웹드라이버 종료
driver.close()
