from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Ruta al ejecutable de Opera
opera_binary_path = r"C:\Users\hanse\AppData\Local\Programs\Opera\launcher.exe"

# Ruta del ChromeDriver descargado
chromedriver_path = r"C:\Users\hanse\OneDrive\Escritorio\chromedriver_win32\chromedriver.exe"

options = Options()
options.binary_location = opera_binary_path

driver = webdriver.Chrome(executable_path=chromedriver_path, options=options)
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://opensource-demo.orangehrmlive.com/")

    # Login
    wait.until(EC.visibility_of_element_located((By.NAME, "username"))).send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.XPATH, '//button[@type="submit"]').click()

    wait.until(EC.visibility_of_element_located((By.XPATH, "//h6[text()='Dashboard']")))
    print("Login exitoso")

    # Navegar a Employee List (PIM)
    driver.find_element(By.XPATH, "//span[text()='PIM']").click()
    wait.until(EC.visibility_of_element_located((By.XPATH, "//h6[text()='Employee Information']")))
    print("Página Employee List cargada")

    # Buscar empleado 'Linda'
    search_box = driver.find_element(By.XPATH, "//input[@placeholder='Search']")
    search_box.clear()
    search_box.send_keys("Linda")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    time.sleep(3)
    results = driver.find_elements(By.XPATH, "//div[@role='row']/div[contains(text(),'Linda')]")
    assert len(results) > 0, "No se encontró empleado con nombre Linda"
    print("Prueba lectura: búsqueda exitosa")

    # Prueba de límites: búsqueda con texto largo
    search_box.clear()
    long_text = "a" * 500
    search_box.send_keys(long_text)
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    time.sleep(3)
    no_records = driver.find_elements(By.XPATH, "//span[text()='No Records Found']")
    assert len(no_records) == 1, "No se mostró mensaje de 'No Records Found' con búsqueda límite"
    print("Prueba de límites: búsqueda con texto largo manejada correctamente")

except Exception as e:
    print("Error durante la prueba:", e)

finally:
    driver.quit()
