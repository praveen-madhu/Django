from django.db import models
from core.base_models import MappingModel
from product.models import Product
from course.models import Course


class ProductCourseMapping(MappingModel):
    """
    Maps a Product to a Course.
    - A product-course pair must be unique.
    - Only one primary_mapping=True allowed per product.
    """
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='productcoursemapping')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='productcoursemapping')

    class Meta(MappingModel.Meta):
        db_table = 'product_course_mapping'
        verbose_name = 'Product-Course Mapping'
        verbose_name_plural = 'Product-Course Mappings'
        unique_together = [('product', 'course')]

    def __str__(self):
        return f"{self.product.name} → {self.course.name}"
