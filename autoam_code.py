from selenium import webdriver
from selenium.webdriver.common.by import By
import time

try:
    file_path = input("Enter empty file path: ")
    print(file_path)

    driver = webdriver.Chrome()
    driver.get('https://auto.am')

    cars_element = driver.find_elements(By.CLASS_NAME, 'click-for-gtag')

    href = []

    for car in cars_element:
        href.append(car.get_attribute('href'))

    for url in href:
        driver.get(url)
        time.sleep(2)

        brand_model_year = driver.find_element(By.CSS_SELECTOR, 'h1.bold')
        car_price = driver.find_element(By.CLASS_NAME, 'fnum')
        car_characts = driver.find_element(By.CSS_SELECTOR, '.pad-top-6')

        with open(file_path, 'a', encoding='utf-8') as file:
            file.write(f'{brand_model_year.text} - $ {car_price.text}\n{car_characts.text}\n\n')

except Exception as ex:
    print(ex.__class__.__name__)

finally:
    driver.close()
    driver.quit()