from selenium import webdriver
from selenium.webdriver.opera.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Configura tus rutas
opera_binary_path = r"C:\Users\hanse\AppData\Local\Programs\Opera\launcher.exe"
operadriver_path = r"C:\Users\hanse\OneDrive\Escritorio\opera driver\operadriver_win64\operadriver.exe"

options = Options()
options.binary_location = opera_binary_path

driver = webdriver.Opera(executable_path=operadriver_path, options=options)
wait = WebDriverWait(driver, 10)

try:
    # Abrir página login
    driver.get("https://opensource-demo.orangehrmlive.com/")

    # --- Login (camino feliz) ---
    wait.until(EC.visibility_of_element_located((By.NAME, "username"))).send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.XPATH, '//button[@type="submit"]').click()

    # Esperar que cargue el dashboard (verificar)
    wait.until(EC.visibility_of_element_located((By.XPATH, "//h6[text()='Dashboard']")))

    print("Login exitoso")

    # --- Navegar a módulo Employee List ---
    driver.find_element(By.XPATH, "//span[text()='PIM']").click()

    # Esperar Employee List visible
    wait.until(EC.visibility_of_element_located((By.XPATH, "//h6[text()='Employee Information']")))

    print("Página Employee List cargada")

    # --- Prueba lectura: buscar un empleado existente ---
    search_box = driver.find_element(By.XPATH, "//input[@placeholder='Search']")
    search_box.clear()
    search_box.send_keys("Linda")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    time.sleep(3)  # espera para que carguen resultados (mejor esperar explícito en prod)

    # Verificar que aparece al menos un resultado con "Linda"
    results = driver.find_elements(By.XPATH, "//div[@role='row']/div[contains(text(),'Linda')]")
    assert len(results) > 0, "No se encontró empleado con nombre Linda"

    print("Prueba lectura: búsqueda exitosa")

    # --- Prueba de límites: búsqueda con texto muy largo ---
    search_box = driver.find_element(By.XPATH, "//input[@placeholder='Search']")
    search_box.clear()
    long_text = "a" * 500  # cadena muy larga
    search_box.send_keys(long_text)
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    time.sleep(3)

    # Verificar que no se rompa la página y muestra "No Records Found"
    no_records = driver.find_elements(By.XPATH, "//span[text()='No Records Found']")
    assert len(no_records) == 1, "No se mostró mensaje de 'No Records Found' con búsqueda límite"

    print("Prueba de límites: búsqueda con texto largo manejada correctamente")

except Exception as e:
    print("Error durante la prueba:", e)

finally:
    driver.quit()
