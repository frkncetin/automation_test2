"""
Login Page - SOLID prensipler uygulanmış
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.components.page_components import FormComponent
from pages.interfaces.page_interfaces import INavigable, IFormPage


class LoginPage(BasePage, INavigable, IFormPage):
    """Login Page Object - SOLID prensipler uygulanmış"""
    
    # Page URL
    PAGE_URL = "/login"
    
    # Locators - Header
    _LOGO = (By.CSS_SELECTOR, ".logo svg")
    _LOGIN_TITLE = (By.CSS_SELECTOR, "h1.login-title")
    _LOGIN_SUBTITLE = (By.CSS_SELECTOR, "p.login-subtitle")
    
    # Locators - Form Fields
    _USERNAME_INPUT = (By.ID, "username")
    _PASSWORD_INPUT = (By.ID, "password")
    
    # Locators - Button
    _LOGIN_BUTTON = (By.CSS_SELECTOR, "button.login-button[type='submit']")
    
    # Locators - Form
    _LOGIN_FORM = (By.CSS_SELECTOR, "form.login-form")
    
    # Locators - Demo Info
    _DEMO_INFO = (By.CSS_SELECTOR, ".demo-info")
    _DEMO_USERS = (By.CSS_SELECTOR, ".demo-user")
    
    # Locators - Error Messages
    _ERROR_MESSAGE = (By.CSS_SELECTOR, ".error-message, .alert-danger, .login-error")
    
    # Test Credentials
    ADMIN_USERNAME = "admin"
    ADMIN_PASSWORD = "admin123"
    CUSTOMER_USERNAME = "ahmet.yilmaz"
    CUSTOMER_PASSWORD = "customer123"
    
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)
        self.form_component = FormComponent(driver, timeout)
    
    # INavigable Implementation
    def navigate_to(self, base_url):
        """Login sayfasına gider"""
        full_url = f"{base_url}{self.PAGE_URL}"
        super().navigate_to(full_url)
    
    # Header/Logo Methods
    def get_login_title(self):
        """Login başlığını döndürür"""
        return self.get_text(self._LOGIN_TITLE)
    
    def get_login_subtitle(self):
        """Login alt başlığını döndürür"""
        return self.get_text(self._LOGIN_SUBTITLE)
    
    def is_logo_visible(self):
        """Logo'nun görünür olduğunu kontrol eder"""
        return self.is_element_visible(self._LOGO)
    
    # IFormPage Implementation
    def fill_form(self, data):
        """Login formunu doldurur
        Args:
            data (dict): {'username': str, 'password': str}
        """
        self.form_component.fill_text_field(self._USERNAME_INPUT, data.get('username'))
        self.form_component.fill_text_field(self._PASSWORD_INPUT, data.get('password'))
    
    def submit_form(self):
        """Login formunu gönderir"""
        self.form_component.submit_form_with_js(self._LOGIN_BUTTON)
    
    def is_form_valid(self):
        """Formun geçerli olup olmadığını kontrol eder"""
        return self.form_component.is_form_valid(self._LOGIN_FORM)
    
    # Form Field Methods
    def enter_username(self, username):
        """Kullanıcı adı alanına değer girer"""
        self.enter_text(self._USERNAME_INPUT, username)
    
    def enter_password(self, password):
        """Şifre alanına değer girer"""
        self.enter_text(self._PASSWORD_INPUT, password)
    
    def get_username_value(self):
        """Kullanıcı adı alanındaki değeri döndürür"""
        return self.get_value(self._USERNAME_INPUT)
    
    def get_password_value(self):
        """Şifre alanındaki değeri döndürür"""
        return self.get_value(self._PASSWORD_INPUT)
    
    def clear_username(self):
        """Kullanıcı adı alanını temizler"""
        element = self.find_element(self._USERNAME_INPUT)
        element.clear()
    
    def clear_password(self):
        """Şifre alanını temizler"""
        element = self.find_element(self._PASSWORD_INPUT)
        element.clear()
    
    def clear_form(self):
        """Tüm form alanlarını temizler"""
        self.clear_username()
        self.clear_password()
    
    # Login Button Methods
    def click_login_button(self):
        """Login butonuna tıklar"""
        self.form_component.submit_form_with_js(self._LOGIN_BUTTON)
    
    def is_login_button_enabled(self):
        """Login butonunun aktif olup olmadığını kontrol eder"""
        return self.is_enabled(self._LOGIN_BUTTON)
    
    def get_login_button_text(self):
        """Login butonu text'ini döndürür"""
        return self.get_text(self._LOGIN_BUTTON)
    
    # Demo Info Methods
    def get_demo_info_text(self):
        """Demo bilgi text'ini döndürür"""
        return self.get_text(self._DEMO_INFO)
    
    def is_demo_info_visible(self):
        """Demo bilgisinin görünür olduğunu kontrol eder"""
        return self.is_element_visible(self._DEMO_INFO)
    
    def get_demo_users(self):
        """Demo kullanıcı bilgilerini liste olarak döndürür"""
        elements = self.find_elements(self._DEMO_USERS)
        return [elem.text for elem in elements]
    
    # Error/Validation Methods
    def get_error_message(self):
        """Hata mesajını döndürür"""
        try:
            if self.is_element_visible(self._ERROR_MESSAGE, timeout=2):
                return self.get_text(self._ERROR_MESSAGE)
        except:
            pass
        return None
    
    def has_error_message(self):
        """Hata mesajı var mı kontrol eder"""
        return self.get_error_message() is not None
    
    def is_username_field_highlighted(self):
        """Kullanıcı adı alanının hatalı olarak işaretlendiğini kontrol eder"""
        return self.has_css_class(self._USERNAME_INPUT, 'ng-invalid')
    
    def is_password_field_highlighted(self):
        """Şifre alanının hatalı olarak işaretlendiğini kontrol eder"""
        return self.has_css_class(self._PASSWORD_INPUT, 'ng-invalid')
    
    # Combined Login Methods
    def login(self, username, password):
        """Kullanıcı adı ve şifre ile giriş yapar
        Args:
            username (str): Kullanıcı adı
            password (str): Şifre
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
    
    def login_with_admin(self):
        """Admin kullanıcısı ile giriş yapar"""
        self.login(self.ADMIN_USERNAME, self.ADMIN_PASSWORD)
    
    def login_with_customer(self):
        """Müşteri kullanıcısı ile giriş yapar"""
        self.login(self.CUSTOMER_USERNAME, self.CUSTOMER_PASSWORD)
    
    def login_with_credentials(self, credentials):
        """Dictionary ile giriş yapar
        Args:
            credentials (dict): {'username': str, 'password': str}
        """
        self.fill_form(credentials)
        self.submit_form()
    
    # Validation Methods
    def verify_login_page_loaded(self):
        """Login sayfasının yüklendiğini doğrular"""
        assert self.is_element_visible(self._LOGIN_TITLE), "Login başlığı görünmüyor"
        assert self.is_element_visible(self._USERNAME_INPUT), "Kullanıcı adı alanı görünmüyor"
        assert self.is_element_visible(self._PASSWORD_INPUT), "Şifre alanı görünmüyor"
        assert self.is_element_visible(self._LOGIN_BUTTON), "Login butonu görünmüyor"
        return True
    
    def verify_successful_login(self, expected_url_part="/customers"):
        """Başarılı giriş sonrası yönlendirmeyi doğrular
        Args:
            expected_url_part (str): Beklenen URL parçası
        """
        return self.wait_for_url_to_contain(expected_url_part, timeout=5)
    
    def is_on_login_page(self):
        """Login sayfasında olup olmadığını kontrol eder"""
        current_url = self.get_current_url()
        return "/login" in current_url
    
    # Screenshot Methods
    def take_login_screenshot(self, filename="login_page.png"):
        """Login sayfasının screenshot'ını alır"""
        return self.take_screenshot(filename)
    
    def take_error_screenshot(self, filename="login_error.png"):
        """Hata durumunda screenshot alır"""
        return self.take_screenshot(filename)
