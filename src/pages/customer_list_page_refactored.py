"""
Customer List Page - SOLID prensiplere uygun refactor edilmiş versiyon
Dependency Inversion Principle: Bağımlılıklar soyutlamalara (BasePage, Components) dayanır
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.components.page_components import TableComponent, FilterComponent, HeaderComponent
from pages.interfaces.page_interfaces import INavigable, IListPage, IFilterable, ISearchable, IActionable


class CustomerListPageRefactored(BasePage, INavigable, IListPage, IFilterable, ISearchable, IActionable):
    """Müşteri Listeleme Sayfası - SOLID prensipler uygulanmış"""
    
    # Page URL
    PAGE_URL = "/customers"
    
    # Locators - Header
    _PAGE_TITLE = (By.CSS_SELECTOR, "h1.page-title")
    _PAGE_SUBTITLE = (By.CSS_SELECTOR, "p.page-subtitle")
    _ADD_CUSTOMER_BUTTON = (By.CSS_SELECTOR, "a.add-button[href='/customers/create']")
    
    # Locators - Filters
    _ACTIVE_ONLY_CHECKBOX = (By.CSS_SELECTOR, "input[type='checkbox']")
    _SEARCH_INPUT = (By.CSS_SELECTOR, "input.filter-input[placeholder*='Ad, Soyad']")
    _SECTOR_SELECT = (By.CSS_SELECTOR, "select.filter-select")
    _IMPORTANCE_SELECT = (By.CSS_SELECTOR, "div.filter-group:last-child select.filter-select")
    
    # Locators - Table
    _TABLE = (By.CSS_SELECTOR, "table.customers-table")
    _TABLE_HEADERS = (By.CSS_SELECTOR, "table.customers-table thead th")
    _TABLE_ROWS = (By.CSS_SELECTOR, "table.customers-table tbody tr")
    
    # Locators - Table Columns (CSS selectors)
    _CUSTOMER_ID_COLUMN = ".customer-id"
    _CUSTOMER_NAME_COLUMN = ".customer-name"
    _CUSTOMER_EMAIL_COLUMN = ".customer-email"
    _SECTOR_BADGE = ".sector-badge"
    _IMPORTANCE_BADGE = ".importance-badge"
    _STATUS_BADGE = ".status-badge"
    _MANAGER_BADGE = ".manager-badge"
    
    # Locators - Action Buttons
    _VIEW_BUTTON = "button.view-btn"
    _EDIT_BUTTON = "button.edit-btn"
    _TOGGLE_BUTTON = "button.toggle-btn"
    _DELETE_BUTTON = "button.delete-btn"
    
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)
        self.table_component = TableComponent(driver, timeout)
        self.filter_component = FilterComponent(driver, timeout)
        self.header_component = HeaderComponent(driver, timeout)
    
    # INavigable Implementation
    def navigate_to(self, base_url):
        """Müşteri listesi sayfasına gider"""
        full_url = f"{base_url}{self.PAGE_URL}"
        super().navigate_to(full_url)
    
    # Header Methods
    def get_page_title(self):
        """Sayfa başlığını döndürür"""
        return self.header_component.get_header_title(self._PAGE_TITLE)
    
    def get_page_subtitle(self):
        """Sayfa alt başlığını döndürür"""
        return self.header_component.get_header_subtitle(self._PAGE_SUBTITLE)
    
    def click_add_customer_button(self):
        """Yeni Müşteri butonu tıklanır"""
        self.header_component.click_header_button(self._ADD_CUSTOMER_BUTTON)
    
    # IFilterable Implementation
    def apply_filters(self, filters):
        """Filtreleri uygular
        Args:
            filters (dict): {'search': str, 'sector': str, 'importance': str, 'active_only': bool}
        """
        if 'search' in filters:
            self.search(filters['search'])
        
        if 'sector' in filters:
            self.filter_component.apply_dropdown_filter(self._SECTOR_SELECT, filters['sector'])
        
        if 'importance' in filters:
            self.filter_component.apply_dropdown_filter(self._IMPORTANCE_SELECT, filters['importance'])
        
        if 'active_only' in filters:
            self.filter_component.apply_checkbox_filter(self._ACTIVE_ONLY_CHECKBOX, filters['active_only'])
    
    def clear_filters(self):
        """Tüm filtreleri temizler"""
        self.filter_component.clear_text_filter(self._SEARCH_INPUT)
        self.filter_component.reset_dropdown_filter(self._SECTOR_SELECT)
        self.filter_component.reset_dropdown_filter(self._IMPORTANCE_SELECT)
    
    # ISearchable Implementation
    def search(self, query):
        """Arama yapar"""
        self.filter_component.apply_text_filter(self._SEARCH_INPUT, query)
    
    def get_search_results(self):
        """Arama sonuçlarını (tüm müşterileri) döndürür"""
        return self.get_all_items()
    
    # Filter Specific Methods
    def toggle_active_only_filter(self):
        """Sadece Aktif Müşteriler checkbox'ını değiştirir"""
        self.click(self._ACTIVE_ONLY_CHECKBOX)
    
    def is_active_only_checked(self):
        """Aktif Müşteriler checkbox'ının durumunu kontrol eder"""
        return self.is_selected(self._ACTIVE_ONLY_CHECKBOX)
    
    def select_sector(self, sector_value):
        """Sektör filtresini seçer"""
        self.select_by_value(self._SECTOR_SELECT, sector_value)
    
    def select_importance(self, importance_value):
        """Önem seviyesi filtresini seçer"""
        self.select_by_value(self._IMPORTANCE_SELECT, importance_value)
    
    def get_selected_sector(self):
        """Seçili sektör değerini döndürür"""
        return self.get_selected_option_value(self._SECTOR_SELECT)
    
    def get_selected_importance(self):
        """Seçili önem seviyesi değerini döndürür"""
        return self.get_selected_option_value(self._IMPORTANCE_SELECT)
    
    # IListPage Implementation
    def get_item_count(self):
        """Tablodaki müşteri sayısını döndürür"""
        return self.table_component.get_row_count(self._TABLE_ROWS)
    
    def find_item_by_criteria(self, **kwargs):
        """Kriterlere göre müşteri bulur
        Args:
            email (str): Email ile arama
            customer_id (str/int): ID ile arama
        Returns:
            int: Müşteri satır numarası (1'den başlar)
        """
        if 'email' in kwargs:
            return self.find_customer_by_email(kwargs['email'])
        elif 'customer_id' in kwargs:
            return self.find_customer_by_id(kwargs['customer_id'])
        return None
    
    def get_all_items(self):
        """Tablodaki tüm müşterilerin bilgilerini döndürür"""
        customer_count = self.get_item_count()
        all_customers = []
        
        for i in range(1, customer_count + 1):
            all_customers.append(self.get_customer_data(i))
        
        return all_customers
    
    # Table Methods
    def get_table_headers(self):
        """Tablo başlıklarını döndürür"""
        return self.table_component.get_table_headers(self._TABLE_HEADERS)
    
    def get_customer_data(self, row_index):
        """Belirtilen satırdaki müşteri bilgilerini dict olarak döndürür"""
        row = self.table_component.get_row_by_index(self._TABLE_ROWS, row_index - 1)
        
        if not row:
            raise ValueError(f"Geçersiz satır numarası: {row_index}")
        
        return {
            'id': self.table_component.get_cell_text(row, self._CUSTOMER_ID_COLUMN),
            'name': row.find_elements(By.CSS_SELECTOR, self._CUSTOMER_NAME_COLUMN)[0].text,
            'surname': row.find_elements(By.CSS_SELECTOR, self._CUSTOMER_NAME_COLUMN)[1].text,
            'email': self.table_component.get_cell_text(row, self._CUSTOMER_EMAIL_COLUMN),
            'phone': row.find_elements(By.TAG_NAME, "td")[4].text,
            'sector': self._get_cell_text_safe(row, self._SECTOR_BADGE),
            'importance': self.table_component.get_cell_text(row, self._IMPORTANCE_BADGE),
            'status': self.table_component.get_cell_text(row, self._STATUS_BADGE),
            'manager': self.table_component.get_cell_text(row, self._MANAGER_BADGE)
        }
    
    def _get_cell_text_safe(self, row_element, css_selector):
        """Hücre text'ini güvenli şekilde döndürür"""
        try:
            elements = row_element.find_elements(By.CSS_SELECTOR, css_selector)
            return elements[0].text if elements else "-"
        except:
            return "-"
    
    def find_customer_by_email(self, email):
        """Email adresine göre müşteri bulur"""
        return self.table_component.find_row_by_cell_value(
            self._TABLE_ROWS,
            self._CUSTOMER_EMAIL_COLUMN,
            email
        )
    
    def find_customer_by_id(self, customer_id):
        """ID'ye göre müşteri bulur"""
        row_index = self.table_component.find_row_by_cell_value(
            self._TABLE_ROWS,
            self._CUSTOMER_ID_COLUMN,
            str(customer_id)
        )
        return row_index + 1 if row_index is not None else None
    
    # IActionable Implementation
    def click_action_button(self, action_type, item_identifier):
        """Belirtilen müşteri için aksiyon butonuna tıklar
        Args:
            action_type (str): 'view', 'edit', 'toggle', 'delete'
            item_identifier (int or str): Satır numarası veya email
        """
        if isinstance(item_identifier, str):
            row_index = self.find_customer_by_email(item_identifier)
        else:
            row_index = item_identifier
        
        if row_index is None:
            raise ValueError(f"Müşteri bulunamadı: {item_identifier}")
        
        row = self.table_component.get_row_by_index(self._TABLE_ROWS, row_index - 1)
        
        button_map = {
            'view': self._VIEW_BUTTON,
            'edit': self._EDIT_BUTTON,
            'toggle': self._TOGGLE_BUTTON,
            'delete': self._DELETE_BUTTON
        }
        
        button_selector = button_map.get(action_type)
        if not button_selector:
            raise ValueError(f"Geçersiz aksiyon tipi: {action_type}")
        
        self.table_component.click_button_in_row(row, button_selector)
    
    # Action Button Methods (Backward Compatibility)
    def click_view_button(self, row_index):
        """Görüntüle butonuna tıklar"""
        self.click_action_button('view', row_index)
    
    def click_edit_button(self, row_index):
        """Düzenle butonuna tıklar"""
        self.click_action_button('edit', row_index)
    
    def click_toggle_button(self, row_index):
        """Toggle butonuna tıklar"""
        self.click_action_button('toggle', row_index)
    
    def click_delete_button(self, row_index):
        """Sil butonuna tıklar"""
        self.click_action_button('delete', row_index)
    
    # Combined Action Methods
    def view_customer_by_email(self, email):
        """Email ile müşteriyi görüntüler"""
        try:
            self.click_action_button('view', email)
            return True
        except ValueError:
            return False
    
    def edit_customer_by_email(self, email):
        """Email ile müşteriyi düzenler"""
        try:
            self.click_action_button('edit', email)
            return True
        except ValueError:
            return False
    
    def delete_customer_by_email(self, email):
        """Email ile müşteriyi siler"""
        try:
            self.click_action_button('delete', email)
            return True
        except ValueError:
            return False
    
    # Validation Methods
    def is_customer_displayed(self, email):
        """Müşterinin tabloda görünür olup olmadığını kontrol eder"""
        return self.find_customer_by_email(email) is not None
    
    def verify_customer_status(self, row_index, expected_status):
        """Müşteri durumunu doğrular"""
        customer = self.get_customer_data(row_index)
        return customer['status'] == expected_status
    
    def verify_table_not_empty(self):
        """Tablonun boş olmadığını doğrular"""
        return self.get_item_count() > 0
