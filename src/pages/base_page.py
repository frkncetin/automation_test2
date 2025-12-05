"""
Base Page Class - Tüm page object'lerin miras alacağı temel sınıf
Single Responsibility Principle: Ortak sayfa işlemlerini yönetir
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException, NoSuchElementException


class BasePage:
    """Base Page Object - Tüm sayfa nesnelerinin temel sınıfı"""
    
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)
    
    # Navigation Methods
    def navigate_to(self, url):
        """Belirtilen URL'ye gider"""
        self.driver.get(url)
    
    def get_current_url(self):
        """Mevcut URL'yi döndürür"""
        return self.driver.current_url
    
    def get_page_title(self):
        """Sayfa başlığını döndürür"""
        return self.driver.title
    
    # Element Location Methods
    def find_element(self, locator, timeout=None):
        """Element bulur ve döndürür"""
        wait_time = timeout if timeout else self.timeout
        wait = WebDriverWait(self.driver, wait_time)
        return wait.until(EC.presence_of_element_located(locator))
    
    def find_elements(self, locator, timeout=None):
        """Birden fazla element bulur"""
        wait_time = timeout if timeout else self.timeout
        wait = WebDriverWait(self.driver, wait_time)
        return wait.until(EC.presence_of_all_elements_located(locator))
    
    def is_element_visible(self, locator, timeout=None):
        """Elementin görünür olup olmadığını kontrol eder"""
        try:
            wait_time = timeout if timeout else self.timeout
            wait = WebDriverWait(self.driver, wait_time)
            wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False
    
    def is_element_present(self, locator):
        """Elementin DOM'da olup olmadığını kontrol eder"""
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False
    
    def wait_for_element_to_disappear(self, locator, timeout=None):
        """Elementin kaybolmasını bekler"""
        wait_time = timeout if timeout else self.timeout
        wait = WebDriverWait(self.driver, wait_time)
        return wait.until(EC.invisibility_of_element_located(locator))
    
    # Interaction Methods
    def click(self, locator):
        """Element'e tıklar"""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
    
    def click_with_js(self, locator):
        """JavaScript ile tıklar (overlay/intercept sorunları için)"""
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)
    
    def enter_text(self, locator, text):
        """Text input'a değer girer"""
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)
    
    def get_text(self, locator):
        """Element'in text'ini döndürür"""
        element = self.find_element(locator)
        return element.text
    
    def get_attribute(self, locator, attribute_name):
        """Element'in attribute değerini döndürür"""
        element = self.find_element(locator)
        return element.get_attribute(attribute_name)
    
    def get_value(self, locator):
        """Input element'inin value attribute'unu döndürür"""
        return self.get_attribute(locator, 'value')
    
    # Select Methods
    def select_by_value(self, locator, value):
        """Select dropdown'dan value ile seçim yapar"""
        element = self.find_element(locator)
        select = Select(element)
        select.select_by_value(value)
    
    def select_by_visible_text(self, locator, text):
        """Select dropdown'dan görünen text ile seçim yapar"""
        element = self.find_element(locator)
        select = Select(element)
        select.select_by_visible_text(text)
    
    def get_selected_option_value(self, locator):
        """Seçili option'ın value'sunu döndürür"""
        element = self.find_element(locator)
        select = Select(element)
        return select.first_selected_option.get_attribute('value')
    
    def get_selected_option_text(self, locator):
        """Seçili option'ın text'ini döndürür"""
        element = self.find_element(locator)
        select = Select(element)
        return select.first_selected_option.text
    
    # Scroll Methods
    def scroll_to_element(self, locator):
        """Element'e scroll eder"""
        element = self.find_element(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});",
            element
        )
    
    def scroll_to_top(self):
        """Sayfanın en üstüne scroll eder"""
        self.driver.execute_script("window.scrollTo(0, 0);")
    
    def scroll_to_bottom(self):
        """Sayfanın en altına scroll eder"""
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    
    # Validation Methods
    def is_enabled(self, locator):
        """Element'in enabled olup olmadığını kontrol eder"""
        element = self.find_element(locator)
        return element.is_enabled()
    
    def is_selected(self, locator):
        """Element'in selected olup olmadığını kontrol eder (checkbox, radio)"""
        element = self.find_element(locator)
        return element.is_selected()
    
    def has_css_class(self, locator, class_name):
        """Element'in belirtilen CSS class'a sahip olup olmadığını kontrol eder"""
        element = self.find_element(locator)
        classes = element.get_attribute('class')
        return class_name in classes if classes else False
    
    # Wait Methods
    def wait_for_url_to_contain(self, text, timeout=None):
        """URL'nin belirtilen text'i içermesini bekler"""
        wait_time = timeout if timeout else self.timeout
        wait = WebDriverWait(self.driver, wait_time)
        return wait.until(EC.url_contains(text))
    
    def wait_for_url_to_be(self, url, timeout=None):
        """URL'nin belirtilen değer olmasını bekler"""
        wait_time = timeout if timeout else self.timeout
        wait = WebDriverWait(self.driver, wait_time)
        return wait.until(EC.url_to_be(url))
    
    # JavaScript Execution
    def execute_script(self, script, *args):
        """JavaScript kodu çalıştırır"""
        return self.driver.execute_script(script, *args)
    
    # Screenshot
    def take_screenshot(self, filename):
        """Ekran görüntüsü alır"""
        return self.driver.save_screenshot(filename)
