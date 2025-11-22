from bs4 import BeautifulSoup
import pandas as pd
import random
import time
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import chromedriver_autoinstaller

# ChromeDriver avtomatik quraşdırılır
chromedriver_autoinstaller.install()

# Chrome-un avtomatik bağlanmaması üçün detach aktiv edirik
options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)  # 🔹 Əsas sətr: Chrome pəncərəsi avtomatik bağlanmır
options.add_argument("--start-maximized")

service = Service()
driver = webdriver.Chrome(service=service, options=options)

# Sayta keçid
driver.get("https://opendata.az/")

element = driver.find_element(By.XPATH, '//*[@id="__next"]/div/div/div/main/div[2]/div/div/a[7]')
element.click()
sleep(2)

ndmenet = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="__next"]/div/div/div/main/main/article/div[2]/div/a[11]/article'))
)
ndmenet.click()

onbaxis = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="resource-Əlaqə növləri üzrə sərnişin daşınması miqdarı, faizlə"]/div/button'))
)
onbaxis.click()

sleep(random.uniform(3, 8))
driver.execute_script("window.scrollBy(0,500)")
html = driver.page_source
soup = BeautifulSoup(html, "html.parser")
table = soup.find("table")
data_1 = pd.read_html(str(table))[0]

table_2 = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div/div/main/div[3]/div[1]/div[2]/div/div[2]/div/button[2]'))
)
table_2.click()

html = driver.page_source
soup = BeautifulSoup(html, "html.parser")
table = soup.find("table")
data_2 = pd.read_html(str(table))[0]

print(data_1)
print(data_2)

data_1.to_csv(r"C:\Users\ASUS\Desktop\data_1.csv", index=False, encoding="utf-8-sig")
data_2.to_csv(r"C:\Users\ASUS\Desktop\data_2.csv", index=False, encoding="utf-8-sig")

driver.back()
driver.back()

point_3 = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="__next"]/div/div/div/main/main/article/div[2]/div/div[3]/button[3]'))
)
point_3.click()


sernisin_gelir = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="__next"]/div/div/div/main/main/article/div[2]/div/a[2]/article'))
)
sernisin_gelir.click()
on_baxis= WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="resource-Sərnişin daşınmasından əldə olunan gəlir"]/div/button'))
)
on_baxis.click()
sleep(random.uniform(3, 8))
html = driver.page_source
soup = BeautifulSoup(html, "html.parser")
table = soup.find("table")
gelir_1= pd.read_html(str(table))[0]
gelir_1.to_csv(r"C:\Users\ASUS\Desktop\gelir_1.csv", index=False, encoding="utf-8-sig")
driver.back()
driver.back()
point_3 = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="__next"]/div/div/div/main/main/article/div[2]/div/div[3]/button[3]'))
)
point_3.click()
isci_gelir = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="__next"]/div/div/div/main/main/article/div[2]/div/a[9]/article'))
)
isci_gelir.click()
on_baxis=on_baxis= WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="resource-Nəqliyyat müəssisələrində işləyənlərin orta aylıq nominal əmək haqqı"]/div/button'))
)
on_baxis.click()

sleep(random.uniform(3, 8))
driver.execute_script("window.scrollBy(0,500)")
html = driver.page_source
soup = BeautifulSoup(html, "html.parser")
table = soup.find("table")
maas_1 = pd.read_html(str(table))[0]

maas_2= WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div/div/main/div[3]/div[1]/div[2]/div/div[2]/div/button[2]'))
)
maas_2.click()

html = driver.page_source
soup = BeautifulSoup(html, "html.parser")
table = soup.find("table")
maas_2 = pd.read_html(str(table))[0]

print(maas_1)
print(maas_2)

maas_1.to_csv(r"C:\Users\ASUS\Desktop\maas_1.csv", index=False, encoding="utf-8-sig")
maas_2.to_csv(r"C:\Users\ASUS\Desktop\maas_2.csv", index=False, encoding="utf-8-sig")