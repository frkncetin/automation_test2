"""
Page Interface - Sayfa sözleşmeleri (Interface Segregation Principle)
Her interface belirli bir sorumluluğu temsil eder
"""
from abc import ABC, abstractmethod


class INavigable(ABC):
    """Navigasyon yapılabilir sayfalar için interface"""
    
    @abstractmethod
    def navigate_to(self, base_url):
        """Sayfaya gider"""
        pass


class IFormPage(ABC):
    """Form içeren sayfalar için interface"""
    
    @abstractmethod
    def fill_form(self, data):
        """Formu doldurur"""
        pass
    
    @abstractmethod
    def submit_form(self):
        """Formu gönderir"""
        pass
    
    @abstractmethod
    def is_form_valid(self):
        """Form geçerli mi kontrol eder"""
        pass


class IListPage(ABC):
    """Liste/Tablo içeren sayfalar için interface"""
    
    @abstractmethod
    def get_item_count(self):
        """Liste item sayısını döndürür"""
        pass
    
    @abstractmethod
    def find_item_by_criteria(self, **kwargs):
        """Kriterlere göre item bulur"""
        pass
    
    @abstractmethod
    def get_all_items(self):
        """Tüm itemleri döndürür"""
        pass


class IFilterable(ABC):
    """Filtrelenebilir sayfalar için interface"""
    
    @abstractmethod
    def apply_filters(self, filters):
        """Filtreleri uygular"""
        pass
    
    @abstractmethod
    def clear_filters(self):
        """Filtreleri temizler"""
        pass


class ISearchable(ABC):
    """Arama yapılabilir sayfalar için interface"""
    
    @abstractmethod
    def search(self, query):
        """Arama yapar"""
        pass
    
    @abstractmethod
    def get_search_results(self):
        """Arama sonuçlarını döndürür"""
        pass


class IActionable(ABC):
    """Aksiyon butonları olan sayfalar için interface"""
    
    @abstractmethod
    def click_action_button(self, action_type, item_identifier):
        """Belirtilen item için aksiyon butonuna tıklar"""
        pass
