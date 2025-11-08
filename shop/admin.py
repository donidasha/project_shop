from django.contrib import admin
from .models import Item, ShoppingCartItem

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'amount', 'discription', 'type')
    search_fields = ('name', 'price', 'amount', 'discription', 'type')
    list_filter = ("type","price",)
    
admin.site.register(ShoppingCartItem)
