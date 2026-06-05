from django.db import models

class Category(models.Model):          # --- Таблица категорий---
    name = models.CharField(max_length=100, verbose_name="Название категории")

class Product(models.Model):           # --- Таблица товаров---
    name = models.CharField(max_length=200, verbose_name="Название товара")
    description = models.TextField(verbose_name="Описание товара")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    image = models.ImageField(upload_to='products/', null=True, blank=True, verbose_name="Изображение")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата добавления")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Категория")

    brand = models.CharField(max_length=100, verbose_name="Бренд", blank=True)
    warranty = models.CharField(max_length=100, verbose_name="Гарантийный срок", blank=True)
    composition = models.CharField(max_length=200, verbose_name="Состав", blank=True)
    color = models.CharField(max_length=50, verbose_name="Цвет", blank=True)
    purpose = models.CharField(max_length=100, verbose_name="Предназначение", blank=True)
    product_type = models.CharField(max_length=100, verbose_name="Тип товара", blank=True)

    def __str__(self):
        return self.name