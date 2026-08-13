from decimal import Decimal
from django import template

register = template.Library()

TRANSLATIONS = {
    'home': 'الرئيسية',
    'products': 'المنتجات',
    'categories': 'التصنيفات',
    'offers': 'العروض',
    'quantity': 'الكمية',
    'status': 'الحالة',
    'available': 'متوفر',
    'unavailable': 'غير متاح',
    'low stock': 'المخزون قليل',
    'in stock': 'متوفر في المخزون',
    'out of stock': 'غير متوفر',
    'add to cart': 'أضف إلى السلة',
    'view details': 'عرض التفاصيل',
    'search products': 'ابحث في المنتجات',
    'filter by category': 'التصفية حسب التصنيف',
    'all categories': 'كل التصنيفات',
    'back to products': 'العودة إلى المنتجات',
    'login': 'تسجيل الدخول',
    'register': 'إنشاء حساب',
    'logout': 'تسجيل الخروج',
    'discount': 'الخصم',
    'added': 'أضيف في',
    # additional common UI translations
    'total products': 'إجمالي المنتجات',
    'no featured products right now. add featured items in the admin to highlight them here.': 'لا توجد منتجات مميزة حاليًا. أضف عناصر مميزة من لوحة الإدارة لتسليط الضوء عليها هنا.',
    'there are no recent products yet.': 'لا توجد منتجات حديثة حتى الآن.',
    'latest arrivals': 'أحدث الإضافات',
    'featured products': 'منتجات مميزة',
    'explore': 'استكشاف',
    'contact': 'اتصال',
    'resources': 'مصادر',
    'dashboard': 'لوحة التحكم',
    'hello': 'مرحبا',
}


def format_currency(value):
    try:
        amount = Decimal(value)
    except (TypeError, ValueError, Decimal.InvalidOperation):
        return value
    return f"${amount:,.2f}"


@register.filter
def currency(value):
    return format_currency(value)


@register.filter
def discounted_price(product):
    if hasattr(product, 'discounted_price'):
        return format_currency(product.discounted_price)
    return ''


@register.filter
def translate_ar(value):
    text = str(value).strip()
    key = text.lower()
    return TRANSLATIONS.get(key, value)
