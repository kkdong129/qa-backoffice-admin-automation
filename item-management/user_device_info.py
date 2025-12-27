import re
import time
import sys
import csv
import os
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.support.ui import Select
from webdriver_manager.chrome import ChromeDriverManager
from typing import Tuple, Optional, List
from selenium.webdriver.remote.webelement import WebElement

# ==========================================================
# 설정 정보 (환경에 맞게 반드시 수정하세요!)
# ==========================================================
# 이 값들을 실제 어드민 페이지에 맞게 수정해야 합니다
ADMIN_URL = "{URL}"  # 관리자 로그인 페이지 URL
SEARCH_URL = "{URL}"  # App User Management 페이지 URL

# 어드민 계정 정보
USERNAME = "{Account ID}"
PASSWORD = "{Password}"

# 페이지 요소 로케이터 (HTML에 맞게 수정 필수!)
ID_FIELD = (By.ID, "username")
PW_FIELD = (By.ID, "password")
LOGIN_BUTTON = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div[1]/form/button')  # 유연한 로케이터로 변경

# 검색 관련 로케이터
SEARCH_FIELD = (By.XPATH, '//input[@placeholder="Please input"]')  # 검색 입력 필드 로케이터 (플레이스홀더 기반으로 변경)
SEARCH_BUTTON = (By.XPATH, '//button[@type="submit" and contains(., "Search")]')
DETAIL_LINKS = (By.XPATH, '//button[@type="button" and contains(., "Details")]')

# 페이지네이션 로케이터 (Ant Design 기반)
PAGINATION_RIGHT_ARROW = (By.XPATH, '//button[.//span[@aria-label="left"]]')
PAGINATION_RIGHT_ARROW = (By.XPATH, '//button[.//span[@aria-label="right"]]')

# 데이터 추출 로케이터
DATA_ROWS = (By.XPATH, '//table/tbody/tr')

# ==========================================================
# 1. 사용자 정보 입력 및 정규표현식 검사
# ==========================================================
def get_user_input() -> Tuple[Optional[str], Optional[str]]:
    """사용자로부터 핸드폰 번호 또는 이메일 주소를 입력받아 타입을 판별합니다."""

    while True:
        user_input = input("핸드폰 번호 또는 이메일 주소를 입력하세요: ").strip()

        # 정규표현식 패턴 정의
        phone_pattern = re.compile(r"^\d{1,3}-?\d{7,15}$")
        email_pattern = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")

        if not user_input:
            print("입력값이 없습니다. 프로그램을 종료합니다.")
            return None, None

        if phone_pattern.match(user_input):
            # 폰번호는 하이픈 제거 후 반환
            return "phone", user_input
        elif email_pattern.match(user_input):
            return "email", user_input
        else:
            print("입력된 값이 유효한 패턴(핸드폰, 이메일) 중 어느 것에도 해당하지 않습니다. 다시 입력해 주세요.")


# ==========================================================
# 🔍 헬퍼 함수: 현재 페이지 데이터 추출 및 저장
# ==========================================================
def crawl_page_data(driver: webdriver.Chrome, all_extracted_data: List[dict], page_num: int):
    """현재 페이지의 데이터를 추출하여 리스트에 추가합니다."""

    print(f"\n--- 4. 페이지 {page_num} 데이터 추출 시작 ---")

    # 테이블 헤더에 매핑되는 필드 이름을 미리 정의합니다.
    # 인덱스 0(체크박스), 1(썸네일), 8(액션 버튼)은 제외
    FIELD_NAMES = ["Device Name", "PID", "Device ID", "Device Category", "Account", "Status"]

    # 추출할 컬럼의 TD 인덱스 목록
    # 0(체크박스), 1(썸네일) 제외 -> 시작은 2
    TARGET_INDICES = [2, 3, 4, 5, 6, 7]

    try:
        # DATA_ROWS 로케이터가 테이블 행(<tr>)을 직접 찾도록 설정되었다고 가정
        data_rows: List[WebElement] = driver.find_elements(*DATA_ROWS)

        if not data_rows:
            print("현재 페이지에 표시할 데이터가 없습니다.")
            return

        print(f"   -> {len(data_rows)}개 항목 발견.")

        for i, row in enumerate(data_rows):
            # 각 행(row) 내의 모든 td 요소를 찾습니다.
            cols = row.find_elements(By.TAG_NAME, "td")

            if len(cols) > 8:  # 최소한의 컬럼 수 (9개 중 8개 이상)를 확인

                item = {"페이지": page_num}

                for field_index, td_index in enumerate(TARGET_INDICES):
                    # cols[td_index]의 텍스트를 추출
                    field_name = FIELD_NAMES[field_index]

                    # td.text를 사용하여 텍스트 추출
                    item[field_name] = cols[td_index].text

                all_extracted_data.append(item)

        print(f"   -> 추출 완료. 현재까지 총 {len(all_extracted_data)}개 데이터 누적.")

    except Exception as e:
        print(f"데이터 추출 중 오류 발생: {e}")


def save_to_csv(data: List[dict], filename: str):
    """추출된 데이터를 CSV 파일로 저장합니다."""
    if not data:
        print("CSV로 저장할 데이터가 없습니다.")
        return

    # 헤더는 첫 번째 항목의 키를 사용합니다.
    fieldnames = list(data[0].keys())

    try:
        # newline=''은 윈도우에서 빈 줄이 추가되는 것을 방지합니다.
        # encoding='utf-8-sig'는 한글 깨짐을 방지하고 엑셀에서 바로 열 수 있도록 합니다.
        with open(filename, 'w', newline='', encoding='utf-8-sig') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            writer.writeheader()
            writer.writerows(data)

        print(f"\nCSV 파일 저장 성공: '{filename}'에 총 {len(data)}건 저장 완료.")

    except Exception as e:
        print(f"CSV 파일 저장 중 오류 발생: {e}")


# ==========================================================
# 2~5. 로그인, 검색, 이동, 데이터 추출 및 출력 (메인 로직)
# ==========================================================
def run_crawler(user_id_type: str, user_id_value: str):
    print(f"\n--- 검색 정보: 타입={user_id_type}, 값={user_id_value} ---")

    # 1. WebDriver 초기화
    driver = None
    try:
        service = ChromeService(ChromeDriverManager().install())
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")

        driver = webdriver.Chrome(service=service, options=chrome_options)
        print("WebDriver 초기화 완료 (Headless Mode).")

    except Exception as e:
        print(f"   오류 메시지: {e}")
        return

    try:
        # 2. 어드민 페이지 로그인
        print("1. 로그인 시도...")
        driver.get(ADMIN_URL)
        time.sleep(2)

        driver.find_element(*ID_FIELD).send_keys(USERNAME)
        driver.find_element(*PW_FIELD).send_keys(PASSWORD)
        driver.find_element(*LOGIN_BUTTON).click()
        time.sleep(5)

        if ADMIN_URL in driver.current_url:
            print("로그인 실패! ID/PW 또는 로케이터를 확인하세요.")
            return

        # 3. 검색 페이지 이동 및 검색 실행
        print(f"2. 검색 페이지로 이동 및 '{user_id_value}' 검색 시작...")
        driver.get(SEARCH_URL)
        time.sleep(3)

        # 검색 필드에 값 입력 및 검색 버튼 클릭
        driver.find_element(*SEARCH_FIELD).send_keys(user_id_value)
        driver.find_element(*SEARCH_BUTTON).click()
        time.sleep(5)  # 검색 결과 로딩 대기

        # 4. 검색 결과에서 'Details' 버튼 클릭
        print("3. 검색 결과에서 상세 페이지 버튼 찾기...")
        detail_buttons: List[WebElement] = driver.find_elements(*DETAIL_LINKS)

        if not detail_buttons:
            print("검색 결과에 해당하는 'Details' 버튼을 찾지 못했습니다. 크롤링 중단.")
            return

        # 첫 번째 'Details' 버튼 클릭
        print(f"   -> {len(detail_buttons)}개 중 첫 번째 'Details' 버튼 클릭.")
        detail_buttons[0].click()
        time.sleep(5)  # 상세 페이지 로딩 대기

        # 5. 페이지네이션 기반 크롤링 시작
        all_extracted_data = []
        current_page = 1

        while True:
            # 5-1. 현재 페이지 데이터 크롤링
            crawl_page_data(driver, all_extracted_data, current_page)

            # 5-2. 오른쪽 화살표 버튼 상태 확인
            try:
                right_arrow_btn = driver.find_element(*PAGINATION_RIGHT_ARROW)

                # 'disabled' 속성이 있는지 확인
                is_disabled = right_arrow_btn.get_attribute('disabled')

                if is_disabled or is_disabled == 'true':
                    # 오른쪽 화살표가 비활성화된 경우 (마지막 페이지)
                    print("오른쪽 화살표 비활성화. 모든 페이지 크롤링 완료.")
                    break

                # 5-3. 다음 페이지로 이동
                print(f"   -> 다음 페이지로 이동 ({current_page} -> {current_page + 1})")
                right_arrow_btn.click()
                current_page += 1
                time.sleep(5)  # 데이터 로딩 대기

            except Exception as e:
                print(f"페이지네이션 버튼 처리 중 오류 발생. 크롤링 종료: {e}")
                break

        print("\n--- 전체 데이터 추출 완료 ---")
        print(f"최종 누적 데이터 수: {len(all_extracted_data)} 건")
        # print(all_extracted_data) # 전체 데이터 출력 (선택 사항)

        # 6. CSV 파일 저장
        csv_filename = f"user_device_info_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        save_to_csv(all_extracted_data, csv_filename)

        # 최종 데이터 출력 (데이터가 있을 경우)
        if all_extracted_data:
            print("\n=============================================")
            print("        최종 추출 데이터 목록        ")
            print("=============================================")

            # 헤더 추출 (첫 번째 딕셔너리의 키 사용)
            headers = list(all_extracted_data[0].keys())

            # 헤더 출력
            print(" | ".join(headers))
            print("---------------------------------------------")

            # 데이터 출력
            for item in all_extracted_data:
                row_values = [str(item.get(h, '')) for h in headers]
                print(" | ".join(row_values))

        print("\n=============================================")

        # csv_path = save_to_csv(all_extracted_data, csv_filename)

        # # 7. 생성된 CSV 파일 삭제 (스크립트 실행 후 파일을 남기지 않으려면)
        # if csv_path and os.path.exists(csv_path):
        #     os.remove(csv_path)
        #     print(f"생성된 CSV 파일 삭제: {csv_path}")

    except Exception as e:
        print(f"크롤러 실행 중 오류 발생: {e}")

    finally:
        if driver:
            print("\n브라우저 종료.")
            driver.quit()


# ==========================================================
# 메인 실행
# ==========================================================
if __name__ == "__main__":
    print("탑재된 웹드라이버 버전을 참고해주세요.\nChrome Webdriver Version: 142.0.7444.175")
    # 1. 사용자 입력 받기
    user_type, user_value = get_user_input()

    # 2. 크롤러 실행
    if user_value:
        run_crawler(user_type, user_value)
