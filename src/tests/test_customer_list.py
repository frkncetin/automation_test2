import pytest
import time
from pages.customer_list_page import CustomerListPage


class TestCustomerList:
    """Müşteri Listeleme Sayfası Test Senaryoları"""
    
    @pytest.fixture(autouse=True)
    def setup(self, driver, base_url):
        """Her test öncesi çalışır"""
        self.driver = driver
        self.base_url = base_url
        self.customer_list_page = CustomerListPage(driver)
        
        # Müşteri listesi sayfasına git
        self.driver.get(f"{base_url}/customers")
        time.sleep(2)  # Sayfanın yüklenmesini bekle
    
    def test_customer_list_page_elements(self):
        """Müşteri listesi sayfasındaki temel elementlerin görüntülendiğini test eder"""
        # Sayfa başlığını kontrol et
        title = self.customer_list_page.get_page_title()
        assert title == "Bireysel Müşteriler", f"Sayfa başlığı hatalı: {title}"
        
        # Tabloda müşteri olduğunu kontrol et
        customer_count = self.customer_list_page.get_customer_count()
        assert customer_count > 0, "Tabloda hiç müşteri bulunamadı"
        
        # İlk müşterinin bilgilerini al ve kontrol et
        first_customer = self.customer_list_page.get_customer_row(1)
        assert first_customer['id'], "Müşteri ID'si boş"
        assert first_customer['name'], "Müşteri adı boş"
        assert first_customer['email'], "Müşteri e-postası boş"
        
        print(f"✓ Sayfa başlığı: {title}")
        print(f"✓ Toplam müşteri: {customer_count}")
        print(f"✓ İlk müşteri: {first_customer['name']} {first_customer['surname']} - {first_customer['email']}")
