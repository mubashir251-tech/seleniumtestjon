import os

from selenium import webdriver
import time
import boto3
s3 = boto3.client('s3',
                  aws_access_key_id='Aws Access Key',
                  aws_secret_access_key='secret key',
                  region_name='us-east-1',)
driver = webdriver.Chrome()
driver.get("https://aws.amazon.com")
driver.save_screenshot("screenshot_aws_website2.png")
bucket_name = 'test-selenium-s3-bucket'
object_name = 'screenshot_aws_website2.png'
s3.upload_file('screenshot_aws_website2.png', bucket_name, object_name)

time.sleep(5)
driver.quit()
