import time
import math

from selenium import webdriver
from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def click_btn(_bwr : webdriver.Chrome, _select : str) -> None:
	_bwr.find_element(By.CSS_SELECTOR, _select).click()


def to_ans(_bwr : webdriver.Chrome, _btn_select : str = 'button') -> None:
	_bwr.find_element(By.ID, 'answer').send_keys(
		   math.log(abs(12*math.sin(int(_bwr.find_element(By.ID, 'input_value').text))))
	   )
	
	click_btn(_bwr, _btn_select)


def main(_link : str) -> None:
	with webdriver.Chrome() as bwr:
		bwr.get(_link)

		WebDriverWait(bwr, 12).until(
			EC.text_to_be_present_in_element((By.ID, 'price'), '100')
		)

		click_btn(bwr, '[id=book]')

		to_ans(bwr, '[id=solve]')

		time.sleep(4)

		bwr.quit()


if __name__ == '__main__':
	main(_link='https://suninjuly.github.io/explicit_wait2.html')
