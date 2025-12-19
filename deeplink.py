# -*- coding:utf-8 -*-
from selenium import webdriver
from time import sleep

user_id = raw_input('테스트서버에서 팀메세지로 딥링크를 받을 계정의 유저아이디를 입력하세요: ')

while True:
	if len(user_id) != 6:
		print('유저아이디를 잘못 입력하신것 같습니다.')
		user_id = raw_input('팀메세지로 딥링크를 받을 계정의 유저아이디를 다시 입력하세요: ')
	elif len(user_id) == 6:
		break
	else:
		print('유저아이디를 잘못 입력하신것 같습니다.')
		user_id = raw_input('팀메세지로 딥링크를 받을 계정의 유저아이디를 다시 입력하세요: ')

deeplinklist = ["friend", "chatlist", "discover"]

driver = webdriver.Chrome('{chrome_web_driver_path}')
driver.get('{deeplink_url}')

driver.find_element_by_id('id_login').send_keys('{test_id}')
driver.find_element_by_id('id_password').send_keys('{test_pw}')
driver.find_element_by_class_name('primaryAction').click()

sleep(3)

driver.find_element_by_id('id_receiver').send_keys(user_id)
driver.find_element_by_id('id_thumbnailImageUrl').send_keys('{test.jpg}')
driver.find_element_by_id('id_thumbnailImageHeight').send_keys('100')
driver.find_element_by_id('id_thumbnailImageWidth').send_keys('100')

for i in range(0, len(deeplinklist)):
	sleep(1)
	driver.find_element_by_id('id_title').clear()
	driver.find_element_by_id('id_title').send_keys(deeplinklist[i])
	driver.find_element_by_id('id_body').clear()
	driver.find_element_by_id('id_body').send_keys(deeplinklist[i])
	driver.find_element_by_id('id_buttonCaption').clear()
	driver.find_element_by_id('id_buttonCaption').send_keys(deeplinklist[i])
	driver.find_element_by_id('id_linkUrlHost').clear()
	driver.find_element_by_id('id_linkUrlHost').send_keys('azarlive://'+deeplinklist[i])
	driver.find_element_by_id('add_query_param_to_link_url').submit()

print('전송한 딥링크는 총 %d개입니다.' %len(deeplinklist))
driver.close()
