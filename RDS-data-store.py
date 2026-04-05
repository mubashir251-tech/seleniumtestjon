from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time
import pymysql
driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-login/")

time.sleep(5)

input_name = driver.find_element(By.ID, value="username")
input_name.send_keys("student")
input_password = driver.find_element(By.ID, value="password")
input_password.send_keys("Password123")

submit_button = driver.find_element(By.ID, value="submit")
submit_button.click()
time.sleep(5)

driver.quit()

conn = pymysql.connect(
    host='Your mysql databaseendpoint',
    user="username",
    password="password",
    database="database name",
)
cursor = conn.cursor()

create_table_query = """
    CREATE TABLE IF NOT EXISTS form_submission (
        id INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(255),
        password VARCHAR(255)
    )
"""
cursor.execute(create_table_query)

sql = "INSERT INTO form_submission (username, password) VALUES (%s, %s)"
values = ("student", "Password123")

cursor.execute(sql, values)

conn.commit()
conn.close()

