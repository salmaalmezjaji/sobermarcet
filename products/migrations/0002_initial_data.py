from django.db import migrations


def create_initial_data(apps, schema_editor):
    Category = apps.get_model('categories', 'Category')
    Product = apps.get_model('products', 'Product')

    food = Category.objects.create(
        name='Food',
        slug='food',
        description='Fresh groceries, pantry staples and ready-to-enjoy treats.',
        image='categories/category-food.png',
    )
    electronics = Category.objects.create(
        name='Electronics',
        slug='electronics',
        description='Quality electronics and accessories for home and work.',
        image='categories/category-electronics.png',
    )
    health = Category.objects.create(
        name='Health & Wellness',
        slug='health-wellness',
        description='Beauty, personal care and wellness essentials.',
        image='categories/category-health.png',
    )

    Product.objects.create(
        name='Organic Apples',
        slug='organic-apples',
        category=food,
        description='Crisp, organic apples sourced from trusted local farms.',
        price='6.50',
        discount=15,
        quantity=42,
        available=True,
        featured=True,
        image='products/product-apples.png',
    )
    Product.objects.create(
        name='Wireless Headphones',
        slug='wireless-headphones',
        category=electronics,
        description='Comfortable wireless headphones with premium sound quality.',
        price='89.99',
        discount=20,
        quantity=15,
        available=True,
        featured=True,
        image='products/product-headphones.png',
    )
    Product.objects.create(
        name='Vitamin C Serum',
        slug='vitamin-c-serum',
        category=health,
        description='Brightening vitamin C serum to refresh your skin care routine.',
        price='24.99',
        discount=0,
        quantity=30,
        available=True,
        featured=False,
        image='products/product-skincare.png',
    )
    Product.objects.create(
        name='Breakfast Cereal',
        slug='breakfast-cereal',
        category=food,
        description='A hearty breakfast cereal with whole grain goodness.',
        price='7.75',
        discount=10,
        quantity=25,
        available=True,
        featured=False,
        image='products/product-cereal.png',
    )


def reverse_initial_data(apps, schema_editor):
    Category = apps.get_model('categories', 'Category')
    Product = apps.get_model('products', 'Product')

    Product.objects.filter(slug__in=['organic-apples', 'wireless-headphones', 'vitamin-c-serum', 'breakfast-cereal']).delete()
    Category.objects.filter(slug__in=['food', 'electronics', 'health-wellness']).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('products', '0001_initial'),
        ('categories', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_initial_data, reverse_initial_data),
    ]
