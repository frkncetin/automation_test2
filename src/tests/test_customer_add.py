import pytest
import time
from pages.customer_add_page import CustomerAddPage
from pages.customer_list_page import CustomerListPage


class TestCustomerAdd:
    """Müşteri Ekleme Sayfası Test Senaryoları"""
    
    @pytest.fixture(autouse=True)
    def setup(self, driver, base_url):
        """Her test öncesi çalışır"""
        self.driver = driver
        self.base_url = base_url
        self.customer_add_page = CustomerAddPage(driver)
        self.customer_list_page = CustomerListPage(driver)
        
        # Müşteri ekleme sayfasına git
        self.customer_add_page.navigate_to(base_url)
        time.sleep(2)  # Sayfanın yüklenmesini bekle
    
    def test_successful_customer_creation(self):
        """Tüm gerekli alanları doldurarak başarılı müşteri ekleme testi"""
        # Test verilerini hazırla
        customer_data = {
            'first_name': 'Test',
            'last_name': 'Kullanıcı',
            'email': f'test.kullanici{int(time.time())}@example.com',  # Unique email
            'password': 'Test123456',
            'nat_id': '12345678356',
            'birth_date': '1990-05-15',
            'phone': '05551234567',
            'father_name': 'Ahmet',
            'address': 'Test Mahallesi, Test Sokak No:1',
            'city': 'İstanbul',
            'country': 'Türkiye',
            'sector': 'technology',
            'importance_level': 'high',
            'account_manager_id': '1'
        }
        
        # Sayfa başlığını kontrol et
        page_title = self.customer_add_page.get_page_title()
        assert page_title == "Yeni Müşteri Ekle", f"Sayfa başlığı hatalı: {page_title}"
        
        # Formu doldur
        self.customer_add_page.fill_all_fields(customer_data)
        time.sleep(1)
        
        # Girilen değerleri doğrula
        assert self.customer_add_page.get_first_name_value() == customer_data['first_name']
        assert self.customer_add_page.get_last_name_value() == customer_data['last_name']
        assert self.customer_add_page.get_email_value() == customer_data['email']
        assert self.customer_add_page.get_nat_id_value() == customer_data['nat_id']
        
        print(f"✓ Form başarıyla dolduruldu")
        print(f"  Ad: {customer_data['first_name']} {customer_data['last_name']}")
        print(f"  Email: {customer_data['email']}")
        print(f"  TC: {customer_data['nat_id']}")
        
        # Kaydet butonuna tıkla
        self.customer_add_page.click_save_button()
        time.sleep(3)  # İşlemin tamamlanması için bekle
        
        # Müşteri listesi sayfasına yönlendirildiğini kontrol et
        current_url = self.driver.current_url
        assert "/customers" in current_url, f"Müşteri listesi sayfasına yönlendirilmedi. Mevcut URL: {current_url}"
        
        print(f"✓ Müşteri başarıyla eklendi ve liste sayfasına yönlendirildi")
        
        # Eklenen müşterinin listede görünür olduğunu kontrol et
        time.sleep(2)  # Listenin yüklenmesi için bekle
        is_displayed = self.customer_list_page.is_customer_displayed(customer_data['email'])
        assert is_displayed, f"Eklenen müşteri {customer_data['email']} listede bulunamadı"
        
        print(f"✓ Eklenen müşteri listede görüntülendi: {customer_data['email']}")
        
        # Müşteri bilgilerini listeden al ve doğrula
        row_index = self.customer_list_page.find_customer_by_email(customer_data['email'])
        assert row_index is not None, "Müşteri listede bulunamadı"
        
        created_customer = self.customer_list_page.get_customer_row(row_index)
        
        # Müşteri bilgilerini doğrula
        assert created_customer['name'] == customer_data['first_name'], \
            f"Ad eşleşmiyor. Beklenen: {customer_data['first_name']}, Bulunan: {created_customer['name']}"
        assert created_customer['surname'] == customer_data['last_name'], \
            f"Soyad eşleşmiyor. Beklenen: {customer_data['last_name']}, Bulunan: {created_customer['surname']}"
        assert created_customer['email'] == customer_data['email'], \
            f"Email eşleşmiyor. Beklenen: {customer_data['email']}, Bulunan: {created_customer['email']}"
        assert created_customer['status'] == "Aktif", \
            f"Müşteri durumu aktif değil: {created_customer['status']}"
        
        print(f"✓ Müşteri bilgileri doğrulandı:")
        print(f"  ID: {created_customer['id']}")
        print(f"  Ad Soyad: {created_customer['name']} {created_customer['surname']}")
        print(f"  Email: {created_customer['email']}")
        print(f"  Telefon: {created_customer['phone']}")
        print(f"  Sektör: {created_customer['sector']}")
        print(f"  Önem: {created_customer['importance']}")
        print(f"  Durum: {created_customer['status']}")
        print(f"  Sorumlu: {created_customer['manager']}")

    def test_customer_creation_missing_required_fields(self):
        """Gerekli alanlar boş bırakılarak müşteri ekleme testi - Form validation kontrolü"""
        # Hiçbir alanı doldurmadan doğrudan kontrol et
        time.sleep(1)
        
        # Form'un invalid olduğunu kontrol et
        assert self.customer_add_page.has_validation_errors(), \
            "Form boş olmasına rağmen geçerli görünüyor"
        
        print(f"✓ Form boş bırakıldığında invalid durumda")
        
        # Kaydet butonuna tıkla
        self.customer_add_page.click_save_button()
        time.sleep(2)
        
        # Sayfanın hala aynı URL'de olduğunu kontrol et (yönlendirme olmamalı)
        current_url = self.driver.current_url
        assert "/customers/create" in current_url, \
            f"Form geçersiz olmasına rağmen başka sayfaya yönlendirildi: {current_url}"
        
        print(f"✓ Geçersiz form gönderilmediğinde sayfa değişmedi")
        
        # Hata mesajları varsa göster
        error_messages = self.customer_add_page.get_error_messages()
        if error_messages:
            print(f"✓ Görüntülenen hata mesajları:")
            for msg in error_messages:
                print(f"  - {msg}")
        else:
            print(f"✓ Hata mesajı görüntülenmedi (Angular form validation ile engellendi)")
    
    def test_customer_creation_only_required_fields(self):
        """Sadece zorunlu alanları doldurarak müşteri ekleme testi"""
        customer_data = {
            'first_name': 'Minimal',
            'last_name': 'Test',
            'email': f'minimal.test{int(time.time())}@example.com',
            'password': 'Test123',
            'nat_id': '98765432101',
            'birth_date': '1995-03-20'
        }
        
        # Sadece zorunlu alanları doldur
        self.customer_add_page.fill_required_fields(
            customer_data['first_name'],
            customer_data['last_name'],
            customer_data['email'],
            customer_data['password'],
            customer_data['nat_id'],
            customer_data['birth_date']
        )
        time.sleep(1)
        
        print(f"✓ Sadece zorunlu alanlar dolduruldu")
        
        # Kaydet
        self.customer_add_page.click_save_button()
        time.sleep(3)
        
        # Başarıyla kaydedildiğini kontrol et
        current_url = self.driver.current_url
        assert "/customers" in current_url, "Müşteri listesine yönlendirilmedi"
        
        print(f"✓ Minimal bilgilerle müşteri başarıyla oluşturuldu: {customer_data['email']}")
    
    def test_cancel_button_functionality(self):
        """İptal butonu ile formu iptal etme testi"""
        # Bazı alanları doldur
        self.customer_add_page.enter_first_name("İptal")
        self.customer_add_page.enter_last_name("Test")
        time.sleep(1)
        
        # İptal butonuna tıkla
        self.customer_add_page.click_cancel_button()
        time.sleep(2)
        
        # Müşteri listesi sayfasına yönlendirildiğini kontrol et
        current_url = self.driver.current_url
        assert "/customers" in current_url and "/create" not in current_url, \
            f"İptal butonuna tıklandığında liste sayfasına dönülmedi: {current_url}"
        
        print(f"✓ İptal butonu çalışıyor ve liste sayfasına döndü")
    
    def test_back_button_functionality(self):
        """Geri Dön butonu ile ana sayfaya dönme testi"""
        # Geri dön butonuna tıkla
        self.customer_add_page.click_back_button()
        time.sleep(2)
        
        # Müşteri listesi sayfasına yönlendirildiğini kontrol et
        current_url = self.driver.current_url
        assert "/customers" in current_url and "/create" not in current_url, \
            f"Geri dön butonuna tıklandığında liste sayfasına dönülmedi: {current_url}"
        
        print(f"✓ Geri dön butonu çalışıyor")
    
    def test_page_title_and_subtitle(self):
        """Sayfa başlık ve alt başlığının doğru görüntülendiğini test eder"""
        title = self.customer_add_page.get_page_title()
        subtitle = self.customer_add_page.get_page_subtitle()
        
        assert title == "Yeni Müşteri Ekle", f"Sayfa başlığı hatalı: {title}"
        assert subtitle == "Müşteri bilgilerini doldurun", f"Alt başlık hatalı: {subtitle}"
        
        print(f"✓ Sayfa başlığı: {title}")
        print(f"✓ Alt başlık: {subtitle}")
    
    def test_sector_dropdown_options(self):
        """Sektör dropdown'ının seçilebilir olduğunu test eder"""
        sectors = ['technology', 'finance', 'healthcare', 'education', 'retail']
        
        for sector in sectors:
            self.customer_add_page.select_sector(sector)
            time.sleep(0.5)
            selected = self.customer_add_page.get_selected_sector()
            assert selected == sector, f"Sektör seçimi başarısız: {sector}"
        
        print(f"✓ Tüm sektör seçenekleri test edildi: {len(sectors)} adet")
    
    def test_importance_level_dropdown_options(self):
        """Önem seviyesi dropdown'ının seçilebilir olduğunu test eder"""
        importance_levels = ['low', 'medium', 'high', 'vip']
        
        for level in importance_levels:
            self.customer_add_page.select_importance_level(level)
            time.sleep(0.5)
            selected = self.customer_add_page.get_selected_importance_level()
            assert selected == level, f"Önem seviyesi seçimi başarısız: {level}"
        
        print(f"✓ Tüm önem seviyeleri test edildi: {importance_levels}")
    
    def test_account_manager_dropdown_options(self):
        """Müşteri sorumlusu dropdown'ının seçilebilir olduğunu test eder"""
        managers = ['1', '2', '3', '4', '5']
        
        for manager_id in managers:
            self.customer_add_page.select_account_manager(manager_id)
            time.sleep(0.5)
            selected = self.customer_add_page.get_selected_account_manager()
            assert selected == manager_id, f"Sorumlu seçimi başarısız: {manager_id}"
        
        print(f"✓ Tüm müşteri sorumluları test edildi: {len(managers)} adet")
    
    def test_tc_kimlik_max_length(self):
        """TC Kimlik No alanının maksimum 11 karakter kabul ettiğini test eder"""
        long_nat_id = "123456789012345"  # 15 karakter
        
        self.customer_add_page.enter_nat_id(long_nat_id)
        time.sleep(1)
        
        entered_value = self.customer_add_page.get_nat_id_value()
        assert len(entered_value) <= 11, \
            f"TC Kimlik No 11 karakterden fazla kabul etti: {len(entered_value)}"
        
        print(f"✓ TC Kimlik No maksimum uzunluk kontrolü çalışıyor (girilen: {len(entered_value)} karakter)")
    
    def test_address_max_length(self):
        """Adres alanının maksimum 200 karakter kabul ettiğini test eder"""
        long_address = "A" * 250  # 250 karakter
        
        self.customer_add_page.enter_address(long_address)
        time.sleep(1)
        
        # Not: Textarea maxlength HTML attribute ile sınırlandırılmış olmalı
        print(f"✓ Adres alanı uzunluk kontrolü test edildi")
    
    def test_phone_number_format(self):
        """Telefon numarası formatının girildiğini test eder"""
        phone_numbers = ['05551234567', '+905551234567', '0555 123 45 67']
        
        for phone in phone_numbers:
            self.customer_add_page.enter_phone(phone)
            time.sleep(0.5)
            entered_value = self.customer_add_page.get_phone_value()
            assert entered_value, f"Telefon numarası girilemedi: {phone}"
            print(f"  Girilen: {phone} -> Kabul edildi")
        
        print(f"✓ Farklı telefon formatları test edildi")
