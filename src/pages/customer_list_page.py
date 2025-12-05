from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select

class CustomerListPage:
    """Müşteri Listeleme Sayfası için Page Object Model"""
    
    # Page URL
    PAGE_URL = "/customers"
    
    # Locators - Header
    PAGE_TITLE = (By.CSS_SELECTOR, "h1.page-title")
    PAGE_SUBTITLE = (By.CSS_SELECTOR, "p.page-subtitle")
    ADD_CUSTOMER_BUTTON = (By.CSS_SELECTOR, "a.add-button[href='/customers/create']")
    
    # Locators - Filters
    ACTIVE_ONLY_CHECKBOX = (By.CSS_SELECTOR, "input[type='checkbox']")
    SEARCH_INPUT = (By.CSS_SELECTOR, "input.filter-input[placeholder*='Ad, Soyad']")
    SECTOR_SELECT = (By.CSS_SELECTOR, "select.filter-select")
    IMPORTANCE_SELECT = (By.CSS_SELECTOR, "div.filter-group:last-child select.filter-select")
    
    # Locators - Table
    TABLE = (By.CSS_SELECTOR, "table.customers-table")
    TABLE_HEADERS = (By.CSS_SELECTOR, "table.customers-table thead th")
    TABLE_ROWS = (By.CSS_SELECTOR, "table.customers-table tbody tr")
    
    # Locators - Table Columns (dynamic with row index)
    CUSTOMER_ID_COLUMN = ".customer-id"
    CUSTOMER_NAME_COLUMN = ".customer-name"
    CUSTOMER_EMAIL_COLUMN = ".customer-email"
    SECTOR_BADGE = ".sector-badge"
    IMPORTANCE_BADGE = ".importance-badge"
    STATUS_BADGE = ".status-badge"
    MANAGER_BADGE = ".manager-badge"
    
    # Locators - Action Buttons (dynamic with row index)
    VIEW_BUTTON = "button.view-btn"
    EDIT_BUTTON = "button.edit-btn"
    TOGGLE_BUTTON = "button.toggle-btn"
    DELETE_BUTTON = "button.delete-btn"
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    # Navigation Methods
    def navigate_to(self, base_url):
        """Müşteri listesi sayfasına gider
        Args:
            base_url (str): Base URL (örn: http://localhost:4200)
        """
        self.driver.get(f"{base_url}{self.PAGE_URL}")
    
    # Header Methods
    def get_page_title(self):
        """Sayfa başlığını döndürür"""
        return self.wait.until(EC.visibility_of_element_located(self.PAGE_TITLE)).text
    
    def get_page_subtitle(self):
        """Sayfa alt başlığını döndürür (müşteri sayısı bilgisi)"""
        return self.wait.until(EC.visibility_of_element_located(self.PAGE_SUBTITLE)).text
    
    def click_add_customer_button(self):
        """Yeni Müşteri butonu tıklanır"""
        self.wait.until(EC.element_to_be_clickable(self.ADD_CUSTOMER_BUTTON)).click()
    
    # Filter Methods
    def toggle_active_only_filter(self):
        """Sadece Aktif Müşteriler checkbox'ını değiştirir"""
        checkbox = self.wait.until(EC.element_to_be_clickable(self.ACTIVE_ONLY_CHECKBOX))
        checkbox.click()
    
    def is_active_only_checked(self):
        """Aktif Müşteriler checkbox'ının durumunu kontrol eder"""
        checkbox = self.driver.find_element(*self.ACTIVE_ONLY_CHECKBOX)
        return checkbox.is_selected()
    
    def search_customer(self, search_text):
        """Arama kutusuna metin girer"""
        search_input = self.wait.until(EC.visibility_of_element_located(self.SEARCH_INPUT))
        search_input.clear()
        search_input.send_keys(search_text)
    
    def select_sector(self, sector_value):
        """Sektör filtresini seçer
        Args:
            sector_value (str): 'technology', 'finance', 'healthcare', vb.
                               '' (boş string) tüm sektörler için
        """
        select_element = Select(self.wait.until(EC.presence_of_element_located(self.SECTOR_SELECT)))
        select_element.select_by_value(sector_value)
    
    def select_importance(self, importance_value):
        """Önem seviyesi filtresini seçer
        Args:
            importance_value (str): 'low', 'medium', 'high', 'vip'
                                   '' (boş string) tümü için
        """
        select_element = Select(self.wait.until(EC.presence_of_element_located(self.IMPORTANCE_SELECT)))
        select_element.select_by_value(importance_value)
    
    def get_selected_sector(self):
        """Seçili sektör filtresinin değerini döndürür"""
        select_element = Select(self.driver.find_element(*self.SECTOR_SELECT))
        return select_element.first_selected_option.get_attribute('value')
    
    def get_selected_importance(self):
        """Seçili önem seviyesi filtresinin değerini döndürür"""
        select_element = Select(self.driver.find_element(*self.IMPORTANCE_SELECT))
        return select_element.first_selected_option.get_attribute('value')
    
    # Table Methods
    def get_table_headers(self):
        """Tablo başlıklarını liste olarak döndürür"""
        headers = self.wait.until(EC.presence_of_all_elements_located(self.TABLE_HEADERS))
        return [header.text for header in headers]
    
    def get_customer_count(self):
        """Tablodaki müşteri sayısını döndürür"""
        rows = self.driver.find_elements(*self.TABLE_ROWS)
        return len(rows)
    
    def get_customer_row(self, row_index):
        """Belirtilen satırdaki müşteri bilgilerini dict olarak döndürür
        Args:
            row_index (int): Satır numarası (1'den başlar)
        """
        rows = self.wait.until(EC.presence_of_all_elements_located(self.TABLE_ROWS))
        if row_index < 1 or row_index > len(rows):
            raise ValueError(f"Geçersiz satır numarası: {row_index}")
        
        row = rows[row_index - 1]
        
        customer_data = {
            'id': row.find_element(By.CSS_SELECTOR, self.CUSTOMER_ID_COLUMN).text,
            'name': row.find_elements(By.CSS_SELECTOR, self.CUSTOMER_NAME_COLUMN)[0].text,
            'surname': row.find_elements(By.CSS_SELECTOR, self.CUSTOMER_NAME_COLUMN)[1].text,
            'email': row.find_element(By.CSS_SELECTOR, self.CUSTOMER_EMAIL_COLUMN).text,
            'phone': row.find_elements(By.TAG_NAME, "td")[4].text,
            'sector': self._get_element_text_safe(row, self.SECTOR_BADGE),
            'importance': row.find_element(By.CSS_SELECTOR, self.IMPORTANCE_BADGE).text.strip(),
            'status': row.find_element(By.CSS_SELECTOR, self.STATUS_BADGE).text.strip(),
            'manager': row.find_element(By.CSS_SELECTOR, self.MANAGER_BADGE).text
        }
        
        return customer_data
    
    def _get_element_text_safe(self, parent_element, css_selector):
        """Element varsa text'ini, yoksa '-' döndürür"""
        try:
            elements = parent_element.find_elements(By.CSS_SELECTOR, css_selector)
            if elements:
                return elements[0].text
            else:
                return "-"
        except:
            return "-"
    
    def get_all_customers(self):
        """Tablodaki tüm müşterilerin bilgilerini liste olarak döndürür"""
        customer_count = self.get_customer_count()
        all_customers = []
        
        for i in range(1, customer_count + 1):
            all_customers.append(self.get_customer_row(i))
        
        return all_customers
    
    def find_customer_by_email(self, email):
        """Email adresine göre müşteri bulur ve satır numarasını döndürür
        Args:
            email (str): Aranacak email adresi
        Returns:
            int: Müşteri satır numarası (bulunamazsa None)
        """
        rows = self.wait.until(EC.presence_of_all_elements_located(self.TABLE_ROWS))
        
        for index, row in enumerate(rows, start=1):
            email_element = row.find_element(By.CSS_SELECTOR, self.CUSTOMER_EMAIL_COLUMN)
            if email_element.text == email:
                return index
        
        return None
    
    def find_customer_by_id(self, customer_id):
        """ID'ye göre müşteri bulur ve satır numarasını döndürür
        Args:
            customer_id (str/int): Aranacak müşteri ID
        Returns:
            int: Müşteri satır numarası (bulunamazsa None)
        """
        rows = self.wait.until(EC.presence_of_all_elements_located(self.TABLE_ROWS))
        
        for index, row in enumerate(rows, start=1):
            id_element = row.find_element(By.CSS_SELECTOR, self.CUSTOMER_ID_COLUMN)
            if id_element.text == str(customer_id):
                return index
        
        return None
    
    # Action Button Methods
    def click_view_button(self, row_index):
        """Belirtilen satırdaki Görüntüle butonuna tıklar"""
        rows = self.wait.until(EC.presence_of_all_elements_located(self.TABLE_ROWS))
        row = rows[row_index - 1]
        view_btn = row.find_element(By.CSS_SELECTOR, self.VIEW_BUTTON)
        self.wait.until(EC.element_to_be_clickable(view_btn)).click()
    
    def click_edit_button(self, row_index):
        """Belirtilen satırdaki Düzenle butonuna tıklar"""
        rows = self.wait.until(EC.presence_of_all_elements_located(self.TABLE_ROWS))
        row = rows[row_index - 1]
        edit_btn = row.find_element(By.CSS_SELECTOR, self.EDIT_BUTTON)
        self.wait.until(EC.element_to_be_clickable(edit_btn)).click()
    
    def click_toggle_button(self, row_index):
        """Belirtilen satırdaki Pasife Al/Aktife Al butonuna tıklar"""
        rows = self.wait.until(EC.presence_of_all_elements_located(self.TABLE_ROWS))
        row = rows[row_index - 1]
        toggle_btn = row.find_element(By.CSS_SELECTOR, self.TOGGLE_BUTTON)
        self.wait.until(EC.element_to_be_clickable(toggle_btn)).click()
    
    def click_delete_button(self, row_index):
        """Belirtilen satırdaki Sil butonuna tıklar"""
        rows = self.wait.until(EC.presence_of_all_elements_located(self.TABLE_ROWS))
        row = rows[row_index - 1]
        delete_btn = row.find_element(By.CSS_SELECTOR, self.DELETE_BUTTON)
        self.wait.until(EC.element_to_be_clickable(delete_btn)).click()
    
    def get_toggle_button_title(self, row_index):
        """Toggle butonunun title attribute'unu döndürür (Pasife Al / Aktife Al)"""
        rows = self.wait.until(EC.presence_of_all_elements_located(self.TABLE_ROWS))
        row = rows[row_index - 1]
        toggle_btn = row.find_element(By.CSS_SELECTOR, self.TOGGLE_BUTTON)
        return toggle_btn.get_attribute('title')
    
    # Combined Action Methods
    def view_customer_by_email(self, email):
        """Email adresine göre müşteriyi bulur ve görüntüle butonuna tıklar"""
        row_index = self.find_customer_by_email(email)
        if row_index:
            self.click_view_button(row_index)
            return True
        return False
    
    def edit_customer_by_email(self, email):
        """Email adresine göre müşteriyi bulur ve düzenle butonuna tıklar"""
        row_index = self.find_customer_by_email(email)
        if row_index:
            self.click_edit_button(row_index)
            return True
        return False
    
    def delete_customer_by_email(self, email):
        """Email adresine göre müşteriyi bulur ve sil butonuna tıklar"""
        row_index = self.find_customer_by_email(email)
        if row_index:
            self.click_delete_button(row_index)
            return True
        return False
    
    # Validation Methods
    def is_customer_displayed(self, email):
        """Müşterinin tabloda görünür olup olmadığını kontrol eder"""
        return self.find_customer_by_email(email) is not None
    
    def verify_customer_status(self, row_index, expected_status):
        """Müşterinin durumunu doğrular
        Args:
            row_index (int): Satır numarası
            expected_status (str): Beklenen durum ('Aktif' veya 'Pasif')
        """
        customer = self.get_customer_row(row_index)
        return customer['status'] == expected_status
    
    def verify_table_not_empty(self):
        """Tablonun boş olmadığını doğrular"""
        return self.get_customer_count() > 0
    