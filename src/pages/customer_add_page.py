from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select


class CustomerAddPage:
    """Müşteri Ekleme Sayfası için Page Object Model"""
    
    # Page URL
    PAGE_URL = "/customers/create"
    
    # Locators - Header
    PAGE_TITLE = (By.CSS_SELECTOR, "h1.page-title")
    PAGE_SUBTITLE = (By.CSS_SELECTOR, "p.page-subtitle")
    BACK_BUTTON = (By.CSS_SELECTOR, "a.back-button[href='/customers']")
    
    # Locators - Required Fields (*)
    FIRST_NAME_INPUT = (By.ID, "first_name")
    LAST_NAME_INPUT = (By.ID, "last_name")
    EMAIL_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "password")
    NAT_ID_INPUT = (By.ID, "nat_id")
    BIRTH_DATE_INPUT = (By.ID, "birth_date")
    
    # Locators - Optional Fields
    PHONE_INPUT = (By.ID, "phone")
    FATHER_NAME_INPUT = (By.ID, "father_name")
    ADDRESS_TEXTAREA = (By.ID, "address")
    CITY_INPUT = (By.ID, "city")
    COUNTRY_INPUT = (By.ID, "country")
    
    # Locators - Select Fields
    SECTOR_SELECT = (By.ID, "sector")
    IMPORTANCE_LEVEL_SELECT = (By.ID, "importance_level")
    ACCOUNT_MANAGER_SELECT = (By.ID, "account_manager_id")
    
    # Locators - Buttons
    CANCEL_BUTTON = (By.CSS_SELECTOR, "button.btn-secondary")
    SAVE_BUTTON = (By.CSS_SELECTOR, "button.btn-primary[type='submit']")
    
    # Locators - Form
    FORM = (By.TAG_NAME, "form")
    
    # Locators - Error Messages
    ERROR_MESSAGES = (By.CSS_SELECTOR, ".error-message, .form-error, .invalid-feedback, .validation-error")
    FORM_GROUP_ERRORS = (By.CSS_SELECTOR, ".form-group .error, .form-group .ng-invalid")
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    # Navigation Methods
    def navigate_to(self, base_url):
        """Müşteri ekleme sayfasına gider
        Args:
            base_url (str): Base URL (örn: http://localhost:4200)
        """
        self.driver.get(f"{base_url}{self.PAGE_URL}")
    
    # Header Methods
    def get_page_title(self):
        """Sayfa başlığını döndürür"""
        return self.wait.until(EC.visibility_of_element_located(self.PAGE_TITLE)).text
    
    def get_page_subtitle(self):
        """Sayfa alt başlığını döndürür"""
        return self.wait.until(EC.visibility_of_element_located(self.PAGE_SUBTITLE)).text
    
    def click_back_button(self):
        """Geri Dön butonuna tıklar"""
        self.wait.until(EC.element_to_be_clickable(self.BACK_BUTTON)).click()
    
    # Required Fields Methods
    def enter_first_name(self, first_name):
        """Ad alanına değer girer
        Args:
            first_name (str): Müşteri adı
        """
        input_field = self.wait.until(EC.visibility_of_element_located(self.FIRST_NAME_INPUT))
        input_field.clear()
        input_field.send_keys(first_name)
    
    def enter_last_name(self, last_name):
        """Soyad alanına değer girer
        Args:
            last_name (str): Müşteri soyadı
        """
        input_field = self.wait.until(EC.visibility_of_element_located(self.LAST_NAME_INPUT))
        input_field.clear()
        input_field.send_keys(last_name)
    
    def enter_email(self, email):
        """E-posta alanına değer girer
        Args:
            email (str): E-posta adresi
        """
        input_field = self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))
        input_field.clear()
        input_field.send_keys(email)
    
    def enter_password(self, password):
        """Şifre alanına değer girer
        Args:
            password (str): Şifre (en az 6 karakter)
        """
        input_field = self.wait.until(EC.visibility_of_element_located(self.PASSWORD_INPUT))
        input_field.clear()
        input_field.send_keys(password)
    
    def enter_nat_id(self, nat_id):
        """TC Kimlik No alanına değer girer
        Args:
            nat_id (str): TC Kimlik No (11 haneli)
        """
        input_field = self.wait.until(EC.visibility_of_element_located(self.NAT_ID_INPUT))
        input_field.clear()
        input_field.send_keys(nat_id)
    
    def enter_birth_date(self, birth_date):
        """Doğum Tarihi alanına değer girer
        Args:
            birth_date (str): Doğum tarihi (YYYY-MM-DD formatında)
        """
        input_field = self.wait.until(EC.visibility_of_element_located(self.BIRTH_DATE_INPUT))
        input_field.clear()
        input_field.send_keys(birth_date)
    
    # Optional Fields Methods
    def enter_phone(self, phone):
        """Telefon alanına değer girer
        Args:
            phone (str): Telefon numarası
        """
        input_field = self.wait.until(EC.visibility_of_element_located(self.PHONE_INPUT))
        input_field.clear()
        input_field.send_keys(phone)
    
    def enter_father_name(self, father_name):
        """Baba Adı alanına değer girer
        Args:
            father_name (str): Baba adı
        """
        input_field = self.wait.until(EC.visibility_of_element_located(self.FATHER_NAME_INPUT))
        input_field.clear()
        input_field.send_keys(father_name)
    
    def enter_address(self, address):
        """Adres alanına değer girer
        Args:
            address (str): Adres (max 200 karakter)
        """
        textarea = self.wait.until(EC.visibility_of_element_located(self.ADDRESS_TEXTAREA))
        textarea.clear()
        textarea.send_keys(address)
    
    def enter_city(self, city):
        """Şehir alanına değer girer
        Args:
            city (str): Şehir (max 50 karakter)
        """
        input_field = self.wait.until(EC.visibility_of_element_located(self.CITY_INPUT))
        input_field.clear()
        input_field.send_keys(city)
    
    def enter_country(self, country):
        """Ülke alanına değer girer
        Args:
            country (str): Ülke
        """
        input_field = self.wait.until(EC.visibility_of_element_located(self.COUNTRY_INPUT))
        input_field.clear()
        input_field.send_keys(country)
    
    # Select Fields Methods
    def select_sector(self, sector_value):
        """Sektör seçer
        Args:
            sector_value (str): Sektör değeri (technology, finance, healthcare, vb.)
                               '' (boş string) seçim yapmamak için
        """
        select_element = Select(self.wait.until(EC.presence_of_element_located(self.SECTOR_SELECT)))
        select_element.select_by_value(sector_value)
    
    def select_importance_level(self, importance_value):
        """Önem seviyesi seçer
        Args:
            importance_value (str): Önem değeri (low, medium, high, vip)
                                   '' (boş string) seçim yapmamak için
        """
        select_element = Select(self.wait.until(EC.presence_of_element_located(self.IMPORTANCE_LEVEL_SELECT)))
        select_element.select_by_value(importance_value)
    
    def select_account_manager(self, manager_id):
        """Müşteri sorumlusu seçer
        Args:
            manager_id (str): Sorumlu ID (1-5 arası)
                             '' (boş string) seçim yapmamak için
        """
        select_element = Select(self.wait.until(EC.presence_of_element_located(self.ACCOUNT_MANAGER_SELECT)))
        select_element.select_by_value(manager_id)
    
    def get_selected_sector(self):
        """Seçili sektör değerini döndürür"""
        select_element = Select(self.driver.find_element(*self.SECTOR_SELECT))
        return select_element.first_selected_option.get_attribute('value')
    
    def get_selected_importance_level(self):
        """Seçili önem seviyesi değerini döndürür"""
        select_element = Select(self.driver.find_element(*self.IMPORTANCE_LEVEL_SELECT))
        return select_element.first_selected_option.get_attribute('value')
    
    def get_selected_account_manager(self):
        """Seçili müşteri sorumlusu ID'sini döndürür"""
        select_element = Select(self.driver.find_element(*self.ACCOUNT_MANAGER_SELECT))
        return select_element.first_selected_option.get_attribute('value')
    
    # Button Methods
    def click_cancel_button(self):
        """İptal butonuna tıklar"""
        button = self.wait.until(EC.element_to_be_clickable(self.CANCEL_BUTTON))
        self.driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", button)
        button.click()
    
    def click_save_button(self):
        """Kaydet butonuna tıklar"""
        button = self.wait.until(EC.presence_of_element_located(self.SAVE_BUTTON))
        # Butonu görünür alana scroll et
        self.driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", button)
        # JavaScript ile tıkla (footer veya başka element önüne geçse bile çalışır)
        self.driver.execute_script("arguments[0].click();", button)
    
    def is_save_button_enabled(self):
        """Kaydet butonunun aktif olup olmadığını kontrol eder"""
        button = self.driver.find_element(*self.SAVE_BUTTON)
        return button.is_enabled()
    
    # Form Validation Methods
    def get_first_name_value(self):
        """Ad alanındaki değeri döndürür"""
        return self.driver.find_element(*self.FIRST_NAME_INPUT).get_attribute('value')
    
    def get_last_name_value(self):
        """Soyad alanındaki değeri döndürür"""
        return self.driver.find_element(*self.LAST_NAME_INPUT).get_attribute('value')
    
    def get_email_value(self):
        """E-posta alanındaki değeri döndürür"""
        return self.driver.find_element(*self.EMAIL_INPUT).get_attribute('value')
    
    def get_nat_id_value(self):
        """TC Kimlik No alanındaki değeri döndürür"""
        return self.driver.find_element(*self.NAT_ID_INPUT).get_attribute('value')
    
    def get_phone_value(self):
        """Telefon alanındaki değeri döndürür"""
        return self.driver.find_element(*self.PHONE_INPUT).get_attribute('value')
    
    def get_birth_date_value(self):
        """Doğum tarihi alanındaki değeri döndürür"""
        return self.driver.find_element(*self.BIRTH_DATE_INPUT).get_attribute('value')
    
    def is_form_valid(self):
        """Formun geçerli olup olmadığını kontrol eder (ng-invalid class'ı yoksa geçerli)"""
        form = self.driver.find_element(*self.FORM)
        classes = form.get_attribute('class')
        return 'ng-invalid' not in classes
    
    def get_error_messages(self):
        """Sayfadaki tüm hata mesajlarını liste olarak döndürür"""
        try:
            error_elements = self.driver.find_elements(*self.ERROR_MESSAGES)
            return [error.text.strip() for error in error_elements if error.text.strip()]
        except:
            return []
    
    def has_validation_errors(self):
        """Formda validation hatası olup olmadığını kontrol eder"""
        return not self.is_form_valid()
    
    # Combined Methods - Tam Form Doldurma
    def fill_required_fields(self, first_name, last_name, email, password, nat_id, birth_date):
        """Zorunlu alanları doldurur
        Args:
            first_name (str): Ad
            last_name (str): Soyad
            email (str): E-posta
            password (str): Şifre
            nat_id (str): TC Kimlik No
            birth_date (str): Doğum tarihi (YYYY-MM-DD)
        """
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_email(email)
        self.enter_password(password)
        self.enter_nat_id(nat_id)
        self.enter_birth_date(birth_date)
    
    def fill_all_fields(self, customer_data):
        """Tüm form alanlarını dictionary ile doldurur
        Args:
            customer_data (dict): Müşteri bilgileri içeren dictionary
                Örnek: {
                    'first_name': 'Ahmet',
                    'last_name': 'Yılmaz',
                    'email': 'ahmet@example.com',
                    'password': 'password123',
                    'nat_id': '12345678901',
                    'birth_date': '1990-01-01',
                    'phone': '05551234567',
                    'father_name': 'Mehmet',
                    'address': 'Ankara',
                    'city': 'Ankara',
                    'country': 'Türkiye',
                    'sector': 'technology',
                    'importance_level': 'high',
                    'account_manager_id': '1'
                }
        """
        # Zorunlu alanlar
        self.enter_first_name(customer_data['first_name'])
        self.enter_last_name(customer_data['last_name'])
        self.enter_email(customer_data['email'])
        self.enter_password(customer_data['password'])
        self.enter_nat_id(customer_data['nat_id'])
        self.enter_birth_date(customer_data['birth_date'])
        
        # Opsiyonel alanlar (varsa)
        if 'phone' in customer_data and customer_data['phone']:
            self.enter_phone(customer_data['phone'])
        
        if 'father_name' in customer_data and customer_data['father_name']:
            self.enter_father_name(customer_data['father_name'])
        
        if 'address' in customer_data and customer_data['address']:
            self.enter_address(customer_data['address'])
        
        if 'city' in customer_data and customer_data['city']:
            self.enter_city(customer_data['city'])
        
        if 'country' in customer_data and customer_data['country']:
            self.enter_country(customer_data['country'])
        
        if 'sector' in customer_data and customer_data['sector']:
            self.select_sector(customer_data['sector'])
        
        if 'importance_level' in customer_data and customer_data['importance_level']:
            self.select_importance_level(customer_data['importance_level'])
        
        if 'account_manager_id' in customer_data and customer_data['account_manager_id']:
            self.select_account_manager(customer_data['account_manager_id'])
    
    def submit_form(self):
        """Formu gönderir (Kaydet butonuna tıklar)"""
        self.click_save_button()
    
    def fill_and_submit(self, customer_data):
        """Formu doldurur ve gönderir
        Args:
            customer_data (dict): Müşteri bilgileri
        """
        self.fill_all_fields(customer_data)
        self.submit_form()

    def get_error_messages(self):
        """Formdaki hata mesajlarını döndürür"""
        error_elements = self.driver.find_elements(By.CSS_SELECTOR, ".error-message")
        return [elem.text for elem in error_elements if elem.is_displayed()]