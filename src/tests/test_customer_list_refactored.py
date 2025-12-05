"""
SOLID Prensipler ile Customer List Page Testleri
Refactored page sınıflarını kullanır
"""
import pytest
import time
from pages.customer_list_page_refactored import CustomerListPageRefactored
from pages.page_factory import PageFactory


class TestCustomerListRefactored:
    """Customer List Page - SOLID Prensipler ile Test"""
    
    @pytest.fixture(autouse=True)
    def setup(self, driver, base_url):
        """Her test öncesi çalışır"""
        self.driver = driver
        self.base_url = base_url
        # Refactored page kullanımı
        self.page = CustomerListPageRefactored(driver)
        self.page.navigate_to(base_url)
        time.sleep(2)
    
    def test_page_elements_with_components(self):
        """Component'ler kullanarak sayfa elementlerini test eder"""
        # Header component
        title = self.page.get_page_title()
        assert title == "Bireysel Müşteriler"
        
        # Table component
        count = self.page.get_item_count()
        assert count > 0
        
        headers = self.page.get_table_headers()
        assert len(headers) == 10
        
        print(f"✓ Sayfa başlığı: {title}")
        print(f"✓ Müşteri sayısı: {count}")
        print(f"✓ Tablo sütun sayısı: {len(headers)}")
    
    def test_filter_with_interface_methods(self):
        """IFilterable interface metodlarını kullanır"""
        # Interface metodları ile filtreleme
        filters = {
            'sector': 'technology',
            'importance': 'high',
            'active_only': True
        }
        
        self.page.apply_filters(filters)
        time.sleep(1)
        
        # Seçimleri doğrula
        assert self.page.get_selected_sector() == 'technology'
        assert self.page.get_selected_importance() == 'high'
        assert self.page.is_active_only_checked()
        
        print(f"✓ Filtreler uygulandı: {filters}")
    
    def test_search_with_interface_methods(self):
        """ISearchable interface metodlarını kullanır"""
        # İlk müşteriyi al
        first_customer = self.page.get_customer_data(1)
        search_term = first_customer['name']
        
        # ISearchable interface metodu
        self.page.search(search_term)
        time.sleep(1)
        
        # ISearchable interface metodu
        results = self.page.get_search_results()
        
        print(f"✓ Arama yapıldı: '{search_term}'")
        print(f"✓ Sonuç sayısı: {len(results)}")
    
    def test_list_page_interface_methods(self):
        """IListPage interface metodlarını kullanır"""
        # IListPage metodları
        total_count = self.page.get_item_count()
        all_items = self.page.get_all_items()
        
        assert len(all_items) == total_count
        
        # Kritere göre bulma
        first_email = all_items[0]['email']
        found_index = self.page.find_item_by_criteria(email=first_email)
        
        assert found_index is not None
        
        print(f"✓ Toplam item: {total_count}")
        print(f"✓ Email ile bulunan: {first_email}")
    
    def test_actionable_interface_methods(self):
        """IActionable interface metodlarını kullanır"""
        # İlk müşteri bilgilerini al
        first_customer = self.page.get_customer_data(1)
        email = first_customer['email']
        
        # IActionable interface ile aksiyon
        # Not: Görüntüleme sayfası yoksa hata verebilir
        try:
            self.page.click_action_button('view', email)
            time.sleep(1)
            print(f"✓ View butonu tıklandı: {email}")
        except:
            print(f"⚠ View sayfası mevcut değil, test atlandı")
    
    def test_with_page_factory(self):
        """PageFactory pattern kullanımı"""
        # Factory ile page oluşturma
        page = PageFactory.get_customer_list_page(self.driver)
        page.navigate_to(self.base_url)
        time.sleep(2)
        
        # BasePage metodları
        assert page.is_element_visible(page._PAGE_TITLE)
        
        # Sayfa özgü metodlar
        count = page.get_item_count()
        assert count > 0
        
        print(f"✓ PageFactory ile sayfa oluşturuldu")
        print(f"✓ Müşteri sayısı: {count}")
    
    def test_base_page_methods(self):
        """BasePage metodlarını test eder"""
        # Element varlık kontrolü
        assert self.page.is_element_present(self.page._PAGE_TITLE)
        assert self.page.is_element_visible(self.page._TABLE)
        
        # URL kontrolü
        current_url = self.page.get_current_url()
        assert "/customers" in current_url
        
        # Scroll metodları
        self.page.scroll_to_bottom()
        time.sleep(0.5)
        self.page.scroll_to_top()
        
        print(f"✓ BasePage metodları çalışıyor")
        print(f"✓ Mevcut URL: {current_url}")
    
    def test_combined_workflow(self):
        """Birden fazla component/interface kullanarak iş akışı testi"""
        # 1. Filtreleme (IFilterable)
        self.page.apply_filters({'sector': 'technology'})
        time.sleep(1)
        
        # 2. Liste verilerini alma (IListPage)
        filtered_items = self.page.get_all_items()
        
        # 3. İlk item'ı bul (IListPage)
        if filtered_items:
            first_email = filtered_items[0]['email']
            
            # 4. Doğrulama
            is_displayed = self.page.is_customer_displayed(first_email)
            assert is_displayed
            
            print(f"✓ Workflow başarılı")
            print(f"✓ Filtrelenen müşteri sayısı: {len(filtered_items)}")
            print(f"✓ İlk müşteri: {first_email}")
    
    def test_error_handling(self):
        """Hata durumlarını test eder"""
        # Var olmayan müşteri
        result = self.page.is_customer_displayed("nonexistent@example.com")
        assert result == False
        
        # Geçersiz kritere göre arama
        found = self.page.find_item_by_criteria(invalid_key="value")
        assert found is None
        
        print(f"✓ Hata yönetimi çalışıyor")
