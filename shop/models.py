from django.db import models
from django.utils.translation import gettext_lazy as _
from django.contrib.auth import get_user_model

User = get_user_model()

class Item(models.Model):
    name = models.CharField(_("Название"), max_length=100)
    price = models.DecimalField(_("Цена"),max_digits=6, decimal_places=2)
    amount = models.PositiveIntegerField(_("Количество"))
    discription = models.TextField(_("Описание"))
    type = models.CharField(_("Тип"),max_length=100)
    image = models.ImageField('Изображение', upload_to='images/', 
            blank=True, null=True, default='images/default.jpg')
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = _("Товар")
        verbose_name_plural = _("Товары")
        
class ShoppingCartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    
    def __str__(self):
        return self.item.name
