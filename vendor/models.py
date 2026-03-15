from django.db import models
from core.base_models import MasterModel


class Vendor(MasterModel):
    """
    Represents a vendor/supplier entity.
    Inherits: name, code (unique), description, is_active, created_at, updated_at
    """

    class Meta(MasterModel.Meta):
        db_table = 'vendor'
        verbose_name = 'Vendor'
        verbose_name_plural = 'Vendors'
