"""
Login Page Test Senaryoları
Admin ve Customer kullanıcıları ile giriş testleri
"""
import pytest
import time
from pages.login_page import LoginPage
from pages.customer_list_page import CustomerListPage


class TestLogin:
    """Login sayfası test senaryoları"""
    
    @pytest.fixture(autouse=True)
    def setup(self, driver, base_url):
        """Her test öncesi çalışır"""
        self.driver = driver
        self.base_url = base_url
        self.login_page = LoginPage(driver)
        
        # Login sayfasına git
        self.login_page.navigate_to(base_url)
        time.sleep(2)
    
    def test_login_with_admin(self):
        """Admin kullanıcısı ile başarılı giriş testi"""
        # Sayfa yüklendiğini doğrula
        assert self.login_page.verify_login_page_loaded(), "Login sayfası yüklenemedi"
        
        # Sayfa başlık ve logo kontrolü
        title = self.login_page.get_login_title()
        assert title == "CRM Pro", f"Beklenen başlık: 'CRM Pro', Gelen: '{title}'"
        
        subtitle = self.login_page.get_login_subtitle()
        assert subtitle == "Hesabınıza giriş yapın", f"Alt başlık hatalı: '{subtitle}'"
        
        print(f"✓ Login sayfası yüklendi")
        print(f"  Başlık: {title}")
        print(f"  Alt başlık: {subtitle}")
        
        # Admin kullanıcısı ile giriş yap
        self.login_page.login_with_admin()
        time.sleep(3)
        
        # Başarılı giriş kontrolü - URL'in değiştiğini kontrol et
        current_url = self.driver.current_url
        assert "/login" not in current_url, f"Login sayfasından çıkış yapılamadı. Mevcut URL: {current_url}"
        
        # Müşteri listesi sayfasına yönlendirildiğini kontrol et
        assert "/customers" in current_url, f"Müşteri listesi sayfasına yönlendirilmedi. Mevcut URL: {current_url}"
        
        print(f"✓ Admin kullanıcısı başarıyla giriş yaptı")
        print(f"  Kullanıcı adı: {self.login_page.ADMIN_USERNAME}")
        print(f"  Yönlendirilen URL: {current_url}")
        
        # Müşteri listesi sayfasının yüklendiğini doğrula
        customer_list_page = CustomerListPage(self.driver)
        time.sleep(2)
        
        page_title = customer_list_page.get_page_title()
        assert page_title == "Bireysel Müşteriler", f"Müşteri listesi sayfası başlığı hatalı: {page_title}"
        
        print(f"✓ Müşteri listesi sayfası yüklendi: {page_title}")
    
    def test_login_with_customer(self):
        """Customer kullanıcısı ile başarılı giriş testi"""
        # Sayfa yüklendiğini doğrula
        assert self.login_page.verify_login_page_loaded(), "Login sayfası yüklenemedi"
        
        # Demo bilgilerinin görünür olduğunu kontrol et
        assert self.login_page.is_demo_info_visible(), "Demo bilgileri görünmüyor"
        
        demo_users = self.login_page.get_demo_users()
        assert len(demo_users) >= 2, f"En az 2 demo kullanıcı olmalı, bulunan: {len(demo_users)}"
        
        print(f"✓ Login sayfası yüklendi")
        print(f"✓ Demo kullanıcı sayısı: {len(demo_users)}")
        
        # Customer kullanıcısı ile giriş yap
        self.login_page.login_with_customer()
        time.sleep(3)
        
        # Başarılı giriş kontrolü - URL'in değiştiğini kontrol et
        current_url = self.driver.current_url
        assert "/login" not in current_url, f"Login sayfasından çıkış yapılamadı. Mevcut URL: {current_url}"
        
        # Müşteri listesi veya dashboard sayfasına yönlendirildiğini kontrol et
        assert "/customers" in current_url or "/dashboard" in current_url, \
            f"Giriş sonrası uygun sayfaya yönlendirilmedi. Mevcut URL: {current_url}"
        
        print(f"✓ Customer kullanıcısı başarıyla giriş yaptı")
        print(f"  Kullanıcı adı: {self.login_page.CUSTOMER_USERNAME}")
        print(f"  Yönlendirilen URL: {current_url}")
        
        # Giriş sonrası sayfa yüklendiğini doğrula
        time.sleep(2)
        page_title = self.driver.title
        print(f"✓ Giriş sonrası sayfa yüklendi: {page_title}")
