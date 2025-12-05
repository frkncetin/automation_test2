# Page Object Model Framework - SOLID Principles

Bu framework, SOLID prensiplerine uygun olarak tasarlanmış bir Page Object Model yapısıdır.

## 📁 Klasör Yapısı

```
src/
├── pages/
│   ├── base_page.py                      # Tüm page'lerin miras aldığı temel sınıf
│   ├── components/
│   │   └── page_components.py            # Yeniden kullanılabilir UI bileşenleri
│   ├── interfaces/
│   │   └── page_interfaces.py            # Sayfa sözleşmeleri (Interface)
│   ├── page_factory.py                   # Page nesnelerini oluşturan factory
│   ├── customer_list_page.py             # Orijinal implementation
│   ├── customer_list_page_refactored.py  # SOLID uyumlu versiyon
│   ├── customer_add_page.py              # Orijinal implementation
│   └── customer_add_page_refactored.py   # SOLID uyumlu versiyon
├── tests/
│   ├── test_customer_list.py
│   └── test_customer_add.py
└── conftest.py
```

## 🎯 SOLID Prensipleri

### 1. **Single Responsibility Principle (SRP)**
Her sınıf tek bir sorumluluğa sahiptir:

- **BasePage**: Ortak sayfa işlemleri (click, find_element, scroll, vb.)
- **FormComponent**: Form işlemleri
- **TableComponent**: Tablo işlemleri
- **FilterComponent**: Filtreleme işlemleri
- **HeaderComponent**: Başlık/header işlemleri

```python
# Örnek: TableComponent sadece tablo işlemlerinden sorumlu
table_component = TableComponent(driver)
headers = table_component.get_table_headers(locator)
row_count = table_component.get_row_count(locator)
```

### 2. **Open/Closed Principle (OCP)**
Sınıflar genişletmeye açık, değişikliğe kapalı:

```python
# Yeni bileşen eklemek için mevcut kodu değiştirmeye gerek yok
class NewComponent(BasePage):
    def new_functionality(self):
        # Yeni özellik
        pass
```

### 3. **Liskov Substitution Principle (LSP)**
Tüm page sınıfları BasePage'den türer ve yerine kullanılabilir:

```python
# Her page BasePage özelliklerini miras alır
class CustomerListPageRefactored(BasePage):
    # BasePage metodları kullanılabilir
    def navigate_to(self, base_url):
        super().navigate_to(f"{base_url}{self.PAGE_URL}")
```

### 4. **Interface Segregation Principle (ISP)**
Sınıflar sadece ihtiyaç duydukları interface'leri implement eder:

```python
# CustomerListPage birden fazla interface implement eder
class CustomerListPageRefactored(BasePage, INavigable, IListPage, IFilterable, ISearchable, IActionable):
    # Her interface'in metodları implement edilir
    pass

# CustomerAddPage sadece ihtiyacı olan interface'leri alır
class CustomerAddPageRefactored(BasePage, INavigable, IFormPage):
    pass
```

**Mevcut Interface'ler:**
- `INavigable`: Navigasyon yapılabilir sayfalar
- `IFormPage`: Form içeren sayfalar
- `IListPage`: Liste/tablo içeren sayfalar
- `IFilterable`: Filtrelenebilir sayfalar
- `ISearchable`: Arama yapılabilir sayfalar
- `IActionable`: Aksiyon butonları olan sayfalar

### 5. **Dependency Inversion Principle (DIP)**
Yüksek seviye modüller düşük seviye modüllere değil, soyutlamalara bağlıdır:

```python
# Page sınıfları BasePage ve Component'lere bağlıdır (soyutlamalar)
class CustomerListPageRefactored(BasePage):
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)
        self.table_component = TableComponent(driver, timeout)
        self.filter_component = FilterComponent(driver, timeout)
```

## 🚀 Kullanım Örnekleri

### Temel Kullanım

```python
from pages.customer_list_page_refactored import CustomerListPageRefactored

# Page nesnesi oluşturma
customer_list = CustomerListPageRefactored(driver)

# Navigasyon
customer_list.navigate_to("http://localhost:4200")

# Filtreleme
filters = {
    'search': 'test@example.com',
    'sector': 'technology',
    'importance': 'high',
    'active_only': True
}
customer_list.apply_filters(filters)

# Liste işlemleri
count = customer_list.get_item_count()
all_customers = customer_list.get_all_items()

# Aksiyon
customer_list.click_action_button('edit', 'test@example.com')
```

### Factory Pattern ile Kullanım

```python
from pages.page_factory import PageFactory

# Factory ile page oluşturma
customer_list = PageFactory.get_customer_list_page(driver)
customer_add = PageFactory.get_customer_add_page(driver)
```

### Component Kullanımı

```python
from pages.components.page_components import FormComponent, TableComponent

# Form işlemleri
form = FormComponent(driver)
form.fill_text_field(locator, "değer")
form.submit_form_with_js(button_locator)

# Tablo işlemleri
table = TableComponent(driver)
headers = table.get_table_headers(header_locator)
row_count = table.get_row_count(row_locator)
```

## 📝 Test Yazma

### Refactored Page ile Test

```python
def test_customer_list_with_refactored_page(driver, base_url):
    page = CustomerListPageRefactored(driver)
    page.navigate_to(base_url)
    
    # Interface metodlarını kullanma
    page.apply_filters({'search': 'ahmet'})
    results = page.get_search_results()
    
    assert len(results) > 0
```

## 🔧 Yeni Sayfa Ekleme

1. **Interface belirle**
```python
class NewPage(BasePage, INavigable, IFormPage):
    pass
```

2. **Component'leri kullan**
```python
def __init__(self, driver, timeout=10):
    super().__init__(driver, timeout)
    self.form_component = FormComponent(driver, timeout)
```

3. **Factory'ye ekle**
```python
@staticmethod
def get_new_page(driver):
    return NewPage(driver)
```

## 🎨 Avantajlar

✅ **Kod Tekrarını Azaltır**: Ortak işlemler BasePage ve Component'lerde  
✅ **Bakım Kolaylığı**: Değişiklik tek yerden yapılır  
✅ **Test Edilebilirlik**: Her bileşen bağımsız test edilebilir  
✅ **Genişletilebilirlik**: Yeni özellikler kolayca eklenir  
✅ **Okunabilirlik**: Interface'ler sayfa yeteneklerini net gösterir  
✅ **Yeniden Kullanılabilirlik**: Component'ler farklı sayfalarda kullanılır

## 📊 Karşılaştırma: Orijinal vs Refactored

### Orijinal Yaklaşım
```python
# Her sayfa kendi metodlarını içerir
class CustomerListPage:
    def click(self, locator):
        # Her sayfada tekrar yazılır
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
```

### Refactored Yaklaşım
```python
# BasePage'den miras alınır
class CustomerListPageRefactored(BasePage):
    # click() metodu BasePage'den gelir
    def custom_method(self):
        self.click(locator)  # BasePage'den
```

## 🔄 Migration Stratejisi

Eski kod ile uyumluluğu korumak için:

1. Orijinal page sınıfları korundu (`customer_list_page.py`)
2. Yeni sınıflar `_refactored` suffix ile eklendi
3. Mevcut testler çalışmaya devam eder
4. Yeni testler refactored sınıfları kullanabilir

```python
# Eski kullanım (hala çalışır)
from pages.customer_list_page import CustomerListPage

# Yeni kullanım (önerilen)
from pages.customer_list_page_refactored import CustomerListPageRefactored
```
