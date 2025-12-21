# -*- coding:utf-8 -*-
from selenium import webdriver
from testfunctions import *
from time import sleep

deeplinklist = [
"login", "friend", "chatlist", "chatroom?id=xx", "discover", "filter_effect", "filter_effect?id=xx", "graphic_effect", "graphic_effect?id=xx", "face_effect", "gender", "region", "setting", "itemshop", "review", "share", "about", "history", "search_friend", "register_myid", "add_friend_by_link", "attribution", "facebook_app_invite", "instagram", "interest", "virtual_location", "nickname", "vip", "gembox", "invite", "select_language", "webview", "add_friend", "my_profile", "history_unlimited", "superdiscover", "item_inventory", "async_main", "async_activities", "async_my_profile", "async_edit_profile", "async_premium_popup", "async_really_popup", "async_whos_interested", "async_message_popup", "actionpoint", "actionpoint_item_exchange", "start_match", "itemshop ", "gemplus_popup", "promo_webview_popup", "async_my_profile", "edit_profile", "async_who_likes_me"
]

#설치된 크롬드라이버의 경로를 추가하여 객체를 생성합니다.
driver = webdriver.Chrome('/Users/damon/Downloads/chromedriver')

driver.get('https://ko.qr-code-generator.com/')
driver.execute_script('window.scrollTo(0,100)')

for i in range(0, len(deeplinklist)):
	Object_SendKeys(Search_Element(driver, 'xpath', '//*[@id="filedrop-container"]/app-navigation/div/div/app-form-url/form/div/div/input'), 'azarlive://'+deeplinklist[i])
	Object_Click(Search_Element(driver, 'xpath', '//*[@id="filedrop-container"]/app-navigation/div/div/app-form-url/form/button'))
	qrimg = Search_Element(driver, 'class_name', 'generator-preview__noframe-body')
	sleep(3)
	qrimg.screenshot(deeplinklist[i]+".png")
	Search_Element(driver, 'xpath', '//*[@id="filedrop-container"]/app-navigation/div/div/app-form-url/form/div/div/input').clear()

driver.close()