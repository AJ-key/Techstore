from django.db import models


class Product(models.Model):
    CATEGORY_PHONE = "phone"
    CATEGORY_LAPTOP = "laptop"
    CATEGORY_ACCESSORY = "accessory"

    CATEGORY_CHOICES = [
        (CATEGORY_PHONE, "Смартфоны"),
        (CATEGORY_LAPTOP, "Ноутбуки"),
        (CATEGORY_ACCESSORY, "Аксессуары"),
    ]

    name = models.CharField("Название", max_length=120)
    brand = models.CharField("Бренд", max_length=80, blank=True)
    category = models.CharField(
        "Категория",
        max_length=20,
        choices=CATEGORY_CHOICES,
        default=CATEGORY_PHONE,
    )
    description = models.TextField("Описание", blank=True)
    price = models.DecimalField("Цена, ₽", max_digits=10, decimal_places=2)
    image = models.ImageField(
        "Изображение товара",
        upload_to="products/",
        blank=True,
        null=True,
    )
    stock = models.PositiveIntegerField("Остаток на складе", default=0)
    is_active = models.BooleanField("Показывать в каталоге", default=True)
    created_at = models.DateTimeField("Добавлено", auto_now_add=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Товар"
        verbose_name_plural = "Товары"

    def __str__(self) -> str:
        return f"{self.name} ({self.brand})" if self.brand else self.name
