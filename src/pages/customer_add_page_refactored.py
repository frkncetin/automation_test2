"""
Customer Add Page - SOLID prensiplere uygun refactor edilmiş versiyon
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.components.page_components import FormComponent, HeaderComponent
from pages.interfaces.page_interfaces import INavigable, IFormPage


class CustomerAddPageRefactored(BasePage, INavigable, IFormPage):
    """Müşteri Ekleme Sayfası - SOLID prensipler uygulanmış"""
    
    # Page URL
    PAGE_URL = "/customers/create"
    
    # Locators - Header
    _PAGE_TITLE = (By.CSS_SELECTOR, "h1.page-title")
    _PAGE_SUBTITLE = (By.CSS_SELECTOR, "p.page-subtitle")
    _BACK_BUTTON = (By.CSS_SELECTOR, "a.back-button[href='/customers']")
    
    # Locators - Required Fields
    _FIRST_NAME_INPUT = (By.ID, "first_name")
    _LAST_NAME_INPUT = (By.ID, "last_name")
    _EMAIL_INPUT = (By.ID, "email")
    _PASSWORD_INPUT = (By.ID, "password")
    _NAT_ID_INPUT = (By.ID, "nat_id")
    _BIRTH_DATE_INPUT = (By.ID, "birth_date")
    
    # Locators - Optional Fields
    _PHONE_INPUT = (By.ID, "phone")
    _FATHER_NAME_INPUT = (By.ID, "father_name")
    _ADDRESS_TEXTAREA = (By.ID, "address")
    _CITY_INPUT = (By.ID, "city")
    _COUNTRY_INPUT = (By.ID, "country")
    
    # Locators - Select Fields
    _SECTOR_SELECT = (By.ID, "sector")
    _IMPORTANCE_LEVEL_SELECT = (By.ID, "importance_level")
    _ACCOUNT_MANAGER_SELECT = (By.ID, "account_manager_id")
    
    # Locators - Buttons
    _CANCEL_BUTTON = (By.CSS_SELECTOR, "button.btn-secondary")
    _SAVE_BUTTON = (By.CSS_SELECTOR, "button.btn-primary[type='submit']")
    
    # Locators - Form
    _FORM = (By.TAG_NAME, "form")
    
    # Locators - Validation
    _ERROR_MESSAGES = (By.CSS_SELECTOR, ".error-message, .form-error, .invalid-feedback, .validation-error")
    
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)
        self.form_component = FormComponent(driver, timeout)
        self.header_component = HeaderComponent(driver, timeout)
    
    # INavigable Implementation
    def navigate_to(self, base_url):
        """Müşteri ekleme sayfasına gider"""
        full_url = f"{base_url}{self.PAGE_URL}"
        super().navigate_to(full_url)
    
    # Header Methods
    def get_page_title(self):
        """Sayfa başlığını döndürür"""
        return self.header_component.get_header_title(self._PAGE_TITLE)
    
    def get_page_subtitle(self):
        """Sayfa alt başlığını döndürür"""
        return self.header_component.get_header_subtitle(self._PAGE_SUBTITLE)
    
    def click_back_button(self):
        """Geri Dön butonuna tıklar"""
        self.header_component.click_header_button(self._BACK_BUTTON)
    
    # IFormPage Implementation
    def fill_form(self, data):
        """Formu dictionary ile doldurur"""
        # Required fields
        self.form_component.fill_text_field(self._FIRST_NAME_INPUT, data.get('first_name'))
        self.form_component.fill_text_field(self._LAST_NAME_INPUT, data.get('last_name'))
        self.form_component.fill_text_field(self._EMAIL_INPUT, data.get('email'))
        self.form_component.fill_text_field(self._PASSWORD_INPUT, data.get('password'))
        self.form_component.fill_text_field(self._NAT_ID_INPUT, data.get('nat_id'))
        self.form_component.fill_text_field(self._BIRTH_DATE_INPUT, data.get('birth_date'))
        
        # Optional fields
        self.form_component.fill_text_field(self._PHONE_INPUT, data.get('phone'))
        self.form_component.fill_text_field(self._FATHER_NAME_INPUT, data.get('father_name'))
        self.form_component.fill_text_field(self._ADDRESS_TEXTAREA, data.get('address'))
        self.form_component.fill_text_field(self._CITY_INPUT, data.get('city'))
        self.form_component.fill_text_field(self._COUNTRY_INPUT, data.get('country'))
        
        # Select fields
        self.form_component.fill_dropdown(self._SECTOR_SELECT, data.get('sector'))
        self.form_component.fill_dropdown(self._IMPORTANCE_LEVEL_SELECT, data.get('importance_level'))
        self.form_component.fill_dropdown(self._ACCOUNT_MANAGER_SELECT, data.get('account_manager_id'))
    
    def submit_form(self):
        """Formu gönderir"""
        self.form_component.submit_form_with_js(self._SAVE_BUTTON)
    
    def is_form_valid(self):
        """Formun geçerli olup olmadığını kontrol eder"""
        return self.form_component.is_form_valid(self._FORM)
    
    # Form Field Methods - Individual
    def enter_first_name(self, first_name):
        """Ad alanına değer girer"""
        self.enter_text(self._FIRST_NAME_INPUT, first_name)
    
    def enter_last_name(self, last_name):
        """Soyad alanına değer girer"""
        self.enter_text(self._LAST_NAME_INPUT, last_name)
    
    def enter_email(self, email):
        """E-posta alanına değer girer"""
        self.enter_text(self._EMAIL_INPUT, email)
    
    def enter_password(self, password):
        """Şifre alanına değer girer"""
        self.enter_text(self._PASSWORD_INPUT, password)
    
    def enter_nat_id(self, nat_id):
        """TC Kimlik No alanına değer girer"""
        self.enter_text(self._NAT_ID_INPUT, nat_id)
    
    def enter_birth_date(self, birth_date):
        """Doğum Tarihi alanına değer girer"""
        self.enter_text(self._BIRTH_DATE_INPUT, birth_date)
    
    def enter_phone(self, phone):
        """Telefon alanına değer girer"""
        self.enter_text(self._PHONE_INPUT, phone)
    
    def enter_father_name(self, father_name):
        """Baba Adı alanına değer girer"""
        self.enter_text(self._FATHER_NAME_INPUT, father_name)
    
    def enter_address(self, address):
        """Adres alanına değer girer"""
        self.enter_text(self._ADDRESS_TEXTAREA, address)
    
    def enter_city(self, city):
        """Şehir alanına değer girer"""
        self.enter_text(self._CITY_INPUT, city)
    
    def enter_country(self, country):
        """Ülke alanına değer girer"""
        self.enter_text(self._COUNTRY_INPUT, country)
    
    # Select Field Methods
    def select_sector(self, sector_value):
        """Sektör seçer"""
        self.select_by_value(self._SECTOR_SELECT, sector_value)
    
    def select_importance_level(self, importance_value):
        """Önem seviyesi seçer"""
        self.select_by_value(self._IMPORTANCE_LEVEL_SELECT, importance_value)
    
    def select_account_manager(self, manager_id):
        """Müşteri sorumlusu seçer"""
        self.select_by_value(self._ACCOUNT_MANAGER_SELECT, manager_id)
    
    def get_selected_sector(self):
        """Seçili sektör değerini döndürür"""
        return self.get_selected_option_value(self._SECTOR_SELECT)
    
    def get_selected_importance_level(self):
        """Seçili önem seviyesi değerini döndürür"""
        return self.get_selected_option_value(self._IMPORTANCE_LEVEL_SELECT)
    
    def get_selected_account_manager(self):
        """Seçili müşteri sorumlusu ID'sini döndürür"""
        return self.get_selected_option_value(self._ACCOUNT_MANAGER_SELECT)
    
    # Button Methods
    def click_cancel_button(self):
        """İptal butonuna tıklar"""
        self.scroll_to_element(self._CANCEL_BUTTON)
        self.click_with_js(self._CANCEL_BUTTON)
    
    def click_save_button(self):
        """Kaydet butonuna tıklar"""
        self.form_component.submit_form_with_js(self._SAVE_BUTTON)
    
    def is_save_button_enabled(self):
        """Kaydet butonunun aktif olup olmadığını kontrol eder"""
        return self.is_enabled(self._SAVE_BUTTON)
    
    # Form Validation Methods
    def get_first_name_value(self):
        """Ad alanındaki değeri döndürür"""
        return self.get_value(self._FIRST_NAME_INPUT)
    
    def get_last_name_value(self):
        """Soyad alanındaki değeri döndürür"""
        return self.get_value(self._LAST_NAME_INPUT)
    
    def get_email_value(self):
        """E-posta alanındaki değeri döndürür"""
        return self.get_value(self._EMAIL_INPUT)
    
    def get_nat_id_value(self):
        """TC Kimlik No alanındaki değeri döndürür"""
        return self.get_value(self._NAT_ID_INPUT)
    
    def get_phone_value(self):
        """Telefon alanındaki değeri döndürür"""
        return self.get_value(self._PHONE_INPUT)
    
    def get_birth_date_value(self):
        """Doğum tarihi alanındaki değeri döndürür"""
        return self.get_value(self._BIRTH_DATE_INPUT)
    
    def get_error_messages(self):
        """Sayfadaki tüm hata mesajlarını döndürür"""
        return self.form_component.get_validation_errors(self._ERROR_MESSAGES)
    
    def has_validation_errors(self):
        """Formda validation hatası olup olmadığını kontrol eder"""
        return not self.is_form_valid()
    
    # Combined Methods
    def fill_required_fields(self, first_name, last_name, email, password, nat_id, birth_date):
        """Zorunlu alanları doldurur"""
        required_data = {
            'first_name': first_name,
            'last_name': last_name,
            'email': email,
            'password': password,
            'nat_id': nat_id,
            'birth_date': birth_date
        }
        self.fill_form(required_data)
    
    def fill_and_submit(self, customer_data):
        """Formu doldurur ve gönderir"""
        self.fill_form(customer_data)
        self.submit_form()
