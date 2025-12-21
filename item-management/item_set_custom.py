# -*- coding:utf-8 -*-
from selenium import webdriver

user_id = raw_input('테스트서버에 아이템을 지급할 계정의 유저아이디를 입력해주세요: ')
item_id = raw_input('지급하실 아이템 아이디를 입력해주세요: ')
item_count = int(raw_input('아이템을 지급할 횟수를 입력해주세요: '))

#전달받은 elements를 검색합니다.
def Search_Element(obj, element_attribute, element_attribute_value):
    if (element_attribute == 'link_text'):
        obj = obj.find_element_by_link_text(element_attribute_value)
        return obj
    elif (element_attribute == 'class_name'):
        obj = obj.find_element_by_class_name(element_attribute_value)
        return obj
    elif (element_attribute == 'name'):
        obj = obj.find_element_by_name(element_attribute_value)
        return obj
    elif (element_attribute == 'id'):
        obj = obj.find_element_by_id(element_attribute_value)
        return obj
    else:
        print('검색에 필요한 Element 유형(%s)을 찾지 못했습니다.' %element_attribute)
        return None

#전달받은 object의 위치에 input_info를 입력합니다.
def Object_SendKeys(obj, input_info):
    if (obj != None):
        obj.send_keys(input_info)
    else:
        print('해당 영역에 키를 입력하지못했습니다.')

#전달받은 object에서 모든 Expire 버튼의 개수를 찾아서 클릭합니다.
def Expire_Botton_Click(obj):
    if (obj.find_elements_by_class_name('btn-expire')):
        expireBtns = obj.find_elements_by_class_name('btn-expire')
        for i in range(len(expireBtns)):
            Object_Click(Search_Element(obj, 'class_name', 'btn-expire'))
        return obj
    else:
        print('해당 영역에서 만료 버튼을 찾을수 없어서 만료 동작을 넘어갑니다.')
        return obj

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

#설치된 크롬드라이버의 경로를 추가하여 객체를 생성합니다.
driver = webdriver.Chrome('{chrome_web_driver_path}')
#driver = webdriver.Safari()

#driver.get('http://username:password@example.com') 형태로 마이크로 어드민의 인증을 통과합니다.
driver.get('{admin_url}')

#아이템보관함 어드민 페이지 접근
Object_Click(Search_Element(driver, 'link_text', 'Item Inventory'))

#지급할 계정의 유저아이디 입력
Object_SendKeys(Search_Element(driver, 'name', 'userId'), user_id)

#지급할 계정의 아이템보관함 접근
Object_Submit(Search_Element(driver, 'class_name', 'input'))

#페이지 로딩을 잠시 기다립니다.
driver.implicitly_wait(10)

#기존 보유아이템을 모두 만료시킵니다.
driver = Expire_Botton_Click(driver)

#페이지 로딩을 잠시 기다립니다.
driver.implicitly_wait(10)

#지급가능한 아이템 ID박스 영역안에 있는 부분을 크롤링하여 Item_ID_List를 생성합니다. 기존 보유 아이템도 같은 클래스명을 사용하므로 꼭 만료 동작 완료 이후에 실행해야합니다.
raw_data = driver.find_elements_by_class_name('item-inventory')
Text_List = []

for raw in raw_data:
   Text_List.append(raw.text)

#크롤링해서 얻은 텍스트를 아이템 아이디 리스트 객체로 생성해줍니다.
Item_ID_List = Text_List

#아이템 지급 카운트 변수
count = 0

#Item_ID_List에 있는 itemID의 개수만큼 반복 지급
for i in range(item_count):
    if item_id in Item_ID_List:
        Object_SendKeys(Search_Element(driver, 'class_name', 'input'), item_id)
        Object_Submit(Search_Element(driver, 'class_name', 'input'))
        count += 1
    else:
        print('이 아이템 아이디는 어드민에서 지급할 수 없습니다!!: %s' %item_id)
        break

print('%s계정에 아이템을 총 %d번 지급했습니다.' %(user_id, count))

#웹드라이버 종료
driver.close()
