import os
import sys

# ensure project path
sys.path.append(r'D:\sobermarket')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'supermarket.settings')

import django
django.setup()

from products.models import Product

imgs = [
    'products/food3.png',
    'products/food4.png',
    'products/food5.png',
    'products/food6.png',
    'products/food7.png',
    'products/food8.png',
    'products/food9.png',
]

products = list(Product.objects.all().order_by('id'))
print('Products count', len(products))
for i, img in enumerate(imgs):
    if i < len(products):
        p = products[i]
        p.image.name = img
        p.save()
        print('Assigned', p.name, '->', p.image.url)
    else:
        print('No more products to assign for', img)

print('Done')
