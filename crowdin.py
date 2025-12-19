# -*- coding:utf-8 -*-
import sys
from selenium import webdriver
from time import sleep
from selenium.common.exceptions import NoSuchElementException
from testfunctions import *

#설치된 크롬드라이버의 경로를 추가하여 객체를 생성합니다.
driver = webdriver.Chrome('{chrome_web_driver_path}')

driver.get('https://accounts.crowdin.com/login')
Object_Click(Search_Element(driver, 'xpath', '//*[@id="sso-component"]/div/a[2]')) #로그인수단 구글계정 클릭
Object_SendKeys(Search_Element(driver, 'xpath', '//*[@id="identifierId"]'), 'damon@hpcnt.com') #계정입력
Object_Click(Search_Element(driver, 'xpath', '//*[@id="identifierNext"]/span')) #다음 클릭
Object_SendKeys(Search_Element(driver, 'xpath', '//*[@id="password"]/div[1]/div/div[1]/input'), 'dnwjd2)7') #비밀번호 입력
Object_Click(Search_Element(driver, 'xpath', '//*[@id="passwordNext"]/span/span')) #다음 클릭

#구글 인증 대기
print('인증 대기 중 10초')
time.sleep(10)

Object_Click(Search_Element(driver, 'xpath', '//*[@id="profile-filter-projects-links"]/a[1]')) #프로젝트 리스트 All 클릭
#Object_Click(Search_Element(driver, 'xpath', '//*[@id="project-383210"]')) #AZAR_iOS_csv 클릭
Object_Click(Search_Element(driver, 'xpath', '//*[@id="project-227183"]')) #AZAR_AOS 클릭
#Object_Click(Search_Element(driver, 'xpath', '//*[@id="project-378524"]')) #AZAR_RN 클릭
#Object_Click(Search_Element(driver, 'xpath', '//*[@id="project-309753"]')) #AZAR_Webview 클릭

Object_Click(Search_Element(driver, 'xpath', '//*[@id="project-languages-wrapper"]/div/div/div[1]/div/div/div/div/ins[3]/div/div/a')) #한국 국기 클릭
Object_Click(Search_Element(driver, 'xpath', '//*[@id="node_131"]/div/div[4]/a')) #strings.xml 클릭
Object_SendKeys(Search_Element(driver, 'xpath', '//*[@id="editor_search_bar"]'), 'health_guideline_popup_content_title') #Search in file
Object_Click(Search_Element(driver, 'xpath', '//*[@id="all-languages-toggler"]')) #Other languages 클릭
time.sleep(10)
languages_list = driver.find_elements_by_class_name('suggestion-text-and-author')
#print(languages_list)

a = []

for i in languages_list:
	a.append(i.text)

#print(a)

for i in range(0, 5):
	long_string = max(a, key=len)
	print(long_string)
	a_index = a.index(long_string)
	a.pop(a_index)

#Object_Click(Search_Element(driver, 'xpath', '')
#Object_Click(Search_Element(driver, 'xpath', '')
#Object_Click(Search_Element(driver, 'xpath', '')
#Object_Click(Search_Element(driver, 'xpath', '')
#Object_Click(Search_Element(driver, 'xpath', '')
