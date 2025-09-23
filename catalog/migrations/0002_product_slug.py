from django.db import migrations, models
from django.utils.text import slugify

def populate_slugs(apps, schema_editor):
    Product = apps.get_model('catalog', 'Product')
    for p in Product.objects.all():
        base = slugify(p.name) or slugify(p.sku)
        slug = base
        i = 1
        while Product.objects.filter(slug=slug).exclude(pk=p.pk).exists() or not slug:
            slug = f"{base}-{i}"
            i += 1
        p.slug = slug
        p.save(update_fields=['slug'])

class Migration(migrations.Migration):
    dependencies = [
        ('catalog', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='product',
            name='slug',
            field=models.SlugField(unique=True, null=True),
        ),
        migrations.RunPython(populate_slugs, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='product',
            name='slug',
            field=models.SlugField(unique=True),
        ),
    ]
