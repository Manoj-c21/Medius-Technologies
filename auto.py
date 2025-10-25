from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

service_obj = Service(r"C:\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
driver.maximize_window()

driver.get("https://docs.google.com/forms/d/e/1FAIpQLSdUCd3UWQ3VOgeg0ZzNeT-xzNawU8AJ7Xidml-w1vhfBcvBWQ/viewform")

wait = WebDriverWait(driver, 15)

text_inputs = wait.until(
    EC.presence_of_all_elements_located((By.XPATH, '//input[@jsname="YPqjbf" and @type="text"]'))
)

def safe_send_keys(element, text):
    driver.execute_script("arguments[0].scrollIntoView(true);", element)
    wait.until(EC.element_to_be_clickable(element))
    element.click()
    element.send_keys(text)
    time.sleep(0.5)  #


safe_send_keys(text_inputs[0], "Manoj C")                    
safe_send_keys(text_inputs[1], "9620673876")                 
safe_send_keys(text_inputs[2], "manojnayaka018@gmail.com")   

textarea = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "textarea.KHxj8b.tL9Q4c")))
safe_send_keys(textarea, "Bangalore rural")

safe_send_keys(text_inputs[3], "562123")

date_field = wait.until(EC.presence_of_element_located((By.XPATH, '//input[@type="date"]')))
driver.execute_script("arguments[0].scrollIntoView(true);", date_field)
date_field.send_keys("2002-05-21")  # ✅ Correct format for HTML date input

safe_send_keys(text_inputs[4], "MALE")
safe_send_keys(text_inputs[5], "GNFPYC")

submit_button = wait.until(
    EC.element_to_be_clickable((By.XPATH, '//span[text()="Submit"]'))
)
driver.execute_script("arguments[0].scrollIntoView(true);", submit_button)
submit_button.click()

time.sleep(2)  
driver.save_screenshot("form_submission.png")

print("Form submitted successfully! Screenshot saved as 'form_submission.png'")

time.sleep(3)
driver.quit()
