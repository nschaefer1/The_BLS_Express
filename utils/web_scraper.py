
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
import requests


def scrape_pre_content(url):
    content = ''
    driver = webdriver.Chrome()
    driver.get(url)
    time.sleep(5)

    pre_blocks = driver.find_elements(By.TAG_NAME, 'pre')
    for block in pre_blocks:
        raw_text = block.get_attribute('textContent')
        content += raw_text + '\n'
    driver.quit()

    return content


def basic_json_get(url):
    data = requests.get(url)
    if data.ok:
        return data.json()
    