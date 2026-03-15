from rest_framework import serializers
from .models import VendorProductMapping
from vendor.serializers import VendorSerializer
from product.serializers import ProductSerializer


class VendorProductMappingSerializer(serializers.ModelSerializer):
    # Nested read-only representations
    vendor_detail = VendorSerializer(source='vendor', read_only=True)
    product_detail = ProductSerializer(source='product', read_only=True)

    class Meta:
        model = VendorProductMapping
        fields = [
            'id', 'vendor', 'product',
            'vendor_detail', 'product_detail',
            'primary_mapping', 'is_active',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'vendor_detail', 'product_detail']

    def validate(self, data):
        vendor = data.get('vendor', getattr(self.instance, 'vendor', None))
        product = data.get('product', getattr(self.instance, 'product', None))
        primary_mapping = data.get('primary_mapping', getattr(self.instance, 'primary_mapping', False))

        # Duplicate mapping check
        qs = VendorProductMapping.objects.filter(vendor=vendor, product=product)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError(
                "A mapping between this vendor and product already exists."
            )

        # Only one primary_mapping per vendor
        if primary_mapping:
            primary_qs = VendorProductMapping.objects.filter(vendor=vendor, primary_mapping=True)
            if self.instance:
                primary_qs = primary_qs.exclude(pk=self.instance.pk)
            if primary_qs.exists():
                raise serializers.ValidationError(
                    "This vendor already has a primary product mapping. "
                    "Only one primary mapping is allowed per vendor."
                )

        return data
