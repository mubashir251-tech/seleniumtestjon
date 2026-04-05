from selenium import webdriver
import time
driver = webdriver.Chrome()
driver.get("https://aws.amazon.com")
driver.save_screenshot("screenshot_aws_website.png")

time.sleep(5)
driver.quit()