from django.db import models
from core.base_models import MappingModel
from vendor.models import Vendor
from product.models import Product


class VendorProductMapping(MappingModel):
    """
    Maps a Vendor to a Product.
    - A vendor-product pair must be unique.
    - Only one primary_mapping=True allowed per vendor.
    """
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='vendorproductmapping')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='vendorproductmapping')

    class Meta(MappingModel.Meta):
        db_table = 'vendor_product_mapping'
        verbose_name = 'Vendor-Product Mapping'
        verbose_name_plural = 'Vendor-Product Mappings'
        unique_together = [('vendor', 'product')]

    def __str__(self):
        return f"{self.vendor.name} → {self.product.name}"
