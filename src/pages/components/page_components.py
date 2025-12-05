"""
Base Components - Yeniden kullanılabilir UI bileşenleri
Open/Closed Principle: Yeni bileşenler eklenebilir, mevcut kod değişmez
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class FormComponent(BasePage):
    """Form işlemleri için yeniden kullanılabilir bileşen"""
    
    def fill_text_field(self, locator, value):
        """Text alanını doldurur"""
        if value:
            self.enter_text(locator, value)
    
    def fill_dropdown(self, locator, value):
        """Dropdown alanını doldurur"""
        if value:
            self.select_by_value(locator, value)
    
    def check_checkbox(self, locator):
        """Checkbox'ı işaretler"""
        if not self.is_selected(locator):
            self.click(locator)
    
    def uncheck_checkbox(self, locator):
        """Checkbox işaretini kaldırır"""
        if self.is_selected(locator):
            self.click(locator)
    
    def toggle_checkbox(self, locator):
        """Checkbox durumunu değiştirir"""
        self.click(locator)
    
    def submit_form_with_js(self, button_locator):
        """Formu JavaScript ile submit eder"""
        self.scroll_to_element(button_locator)
        self.click_with_js(button_locator)
    
    def is_form_valid(self, form_locator):
        """Formun geçerli olup olmadığını kontrol eder"""
        return not self.has_css_class(form_locator, 'ng-invalid')
    
    def get_validation_errors(self, error_locator):
        """Validation hatalarını döndürür"""
        if self.is_element_visible(error_locator, timeout=2):
            error_elements = self.find_elements(error_locator)
            return [error.text.strip() for error in error_elements if error.text.strip()]
        return []


class TableComponent(BasePage):
    """Tablo işlemleri için yeniden kullanılabilir bileşen"""
    
    def get_table_headers(self, header_locator):
        """Tablo başlıklarını döndürür"""
        headers = self.find_elements(header_locator)
        return [header.text for header in headers]
    
    def get_row_count(self, row_locator):
        """Tablo satır sayısını döndürür"""
        rows = self.driver.find_elements(*row_locator)
        return len(rows)
    
    def get_row_by_index(self, row_locator, index):
        """Belirtilen index'teki satırı döndürür"""
        rows = self.find_elements(row_locator)
        if 0 <= index < len(rows):
            return rows[index]
        return None
    
    def get_cell_text(self, row_element, cell_css_selector):
        """Satırdaki hücre text'ini döndürür"""
        try:
            cell = row_element.find_element(By.CSS_SELECTOR, cell_css_selector)
            return cell.text.strip()
        except:
            return ""
    
    def find_row_by_cell_value(self, row_locator, cell_css_selector, value):
        """Belirtilen hücre değerine sahip satırı bulur"""
        rows = self.find_elements(row_locator)
        for index, row in enumerate(rows):
            cell_text = self.get_cell_text(row, cell_css_selector)
            if cell_text == value:
                return index
        return None
    
    def click_button_in_row(self, row_element, button_css_selector):
        """Satırdaki butona tıklar"""
        button = row_element.find_element(By.CSS_SELECTOR, button_css_selector)
        button.click()


class HeaderComponent(BasePage):
    """Sayfa header bileşeni"""
    
    def get_header_title(self, title_locator):
        """Header başlığını döndürür"""
        return self.get_text(title_locator)
    
    def get_header_subtitle(self, subtitle_locator):
        """Header alt başlığını döndürür"""
        return self.get_text(subtitle_locator)
    
    def click_header_button(self, button_locator):
        """Header'daki butona tıklar"""
        self.click(button_locator)


class FilterComponent(BasePage):
    """Filtreleme bileşeni"""
    
    def apply_text_filter(self, input_locator, text):
        """Text filtresi uygular"""
        self.enter_text(input_locator, text)
    
    def apply_dropdown_filter(self, dropdown_locator, value):
        """Dropdown filtresi uygular"""
        self.select_by_value(dropdown_locator, value)
    
    def apply_checkbox_filter(self, checkbox_locator, should_check):
        """Checkbox filtresi uygular"""
        is_checked = self.is_selected(checkbox_locator)
        if should_check and not is_checked:
            self.click(checkbox_locator)
        elif not should_check and is_checked:
            self.click(checkbox_locator)
    
    def clear_text_filter(self, input_locator):
        """Text filtresini temizler"""
        element = self.find_element(input_locator)
        element.clear()
    
    def reset_dropdown_filter(self, dropdown_locator):
        """Dropdown filtresini sıfırlar"""
        self.select_by_value(dropdown_locator, "")
