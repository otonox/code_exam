from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

options = Options()
options.add_argument("--start-maximized")  # 화면 크기 최대로
options.add_experimental_option("detach", True)  # 화면 안꺼짐

driver = webdriver.Chrome(options=options)

url = "https://www.kguide.kr/gjnm/"

driver.get(url)
time.sleep(5)

driver.find_element(
    By.CSS_SELECTOR,
    "#lypop_notice > div.lypop_inr > div.lypop_footer > div.btn_wrap > a",
).click()

# driver.switch_to.frame(0)
# driver.find_element(By.XPATH,"//a[text()='닫기']").click()

# driver.switch_to.frame("myiframe")
# close_btn = driver.find_element(By.CSS_SELECTOR,"#lypop_notice > div.lypop_inr > div.lypop_footer > div.btn_wrap > a")

# close_btn.click()

# try:
#    WebDriverWait(driver, 15).until(
#        EC.frame_to_be_available_and_switch_to_it((By.ID, "layerPop"))
#    )

# query = driver.find_element(By.CSS_SELECTOR,"#lypop_notice > div.lypop_inr > div.lypop_footer > div.btn_wrap > a")
# query.click()
# time.sleep(1)
# except:
##    pass
# finally:#
#   driver.switch_to.default_content()
# try:
#    query = driver.find_element(By.CSS_SELECTOR,".close2")
#    query.click()
# except:
#    pass
