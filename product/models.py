from django.db import models
from core.base_models import MasterModel


class Product(MasterModel):
    """
    Represents a product entity.
    Inherits: name, code (unique), description, is_active, created_at, updated_at
    """

    class Meta(MasterModel.Meta):
        db_table = 'product'
        verbose_name = 'Product'
        verbose_name_plural = 'Products'
