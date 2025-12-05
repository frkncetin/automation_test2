"""
Page Factory - Sayfa nesnelerini oluşturmak için Factory Pattern
Liskov Substitution Principle: Tüm page'ler BasePage'den türer
"""
from pages.customer_list_page import CustomerListPage
from pages.customer_add_page import CustomerAddPage


class PageFactory:
    """Sayfa nesnelerini oluşturan factory sınıfı"""
    
    @staticmethod
    def get_login_page(driver):
        """Login Page nesnesi döndürür"""
        from pages.login_page import LoginPage
        return LoginPage(driver)
    
    @staticmethod
    def get_customer_list_page(driver):
        """Customer List Page nesnesi döndürür"""
        return CustomerListPage(driver)
    
    @staticmethod
    def get_customer_add_page(driver):
        """Customer Add Page nesnesi döndürür"""
        return CustomerAddPage(driver)
    
    # Yeni sayfalar eklenebilir:
    # @staticmethod
    # def get_customer_detail_page(driver):
    #     return CustomerDetailPage(driver)
    # 
    # @staticmethod
    # def get_customer_edit_page(driver):
    #     return CustomerEditPage(driver)
