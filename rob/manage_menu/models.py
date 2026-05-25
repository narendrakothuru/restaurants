from django.db import models

def generate_item_code(category):
    prefix_map = {
        'starters': 'ST',
        'main': 'MN',
        'drinks': 'DR',
        'desserts': 'DS',
    }

    prefix = prefix_map.get(category, 'IT')

    last_item = MenuItem.objects.filter(
        item_code__startswith=prefix
    ).order_by('-item_code').first()

    if last_item and last_item.item_code:
        last_num = int(last_item.item_code.replace(prefix, ''))
        return f"{prefix}{last_num + 1:03d}"

    return f"{prefix}001"


class MenuItem(models.Model):
    item_id = models.AutoField(primary_key=True)

    CATEGORY_CHOICES = [
        ('starters', 'Starters'),
        ('main', 'Main Course'),
        ('drinks', 'Drinks'),
        ('desserts', 'Desserts'),
    ]

    FOOD_CHOICES = [
        ('veg', 'Veg'),
        ('nonveg', 'Non-Veg'),
    ]
    item_code = models.CharField(max_length=10, unique=True,null=True,blank=True)
    item_name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    food_type = models.CharField(max_length=10, choices=FOOD_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    availability = models.CharField(
        max_length=3,
        choices=[('yes', 'Yes'), ('no', 'No')],
        default='yes'
    )
    qr_code = models.CharField(max_length=255)
    image = models.ImageField(upload_to='menu_images/')

    def save(self, *args, **kwargs):
        if not self.item_code:
            self.item_code = generate_item_code(self.category)
        super().save(*args, **kwargs)


    class Meta:
        db_table = 'menu_item'
