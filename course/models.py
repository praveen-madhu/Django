from django.db import models
from core.base_models import MasterModel


class Course(MasterModel):
    """
    Represents a course entity.
    Inherits: name, code (unique), description, is_active, created_at, updated_at
    """

    class Meta(MasterModel.Meta):
        db_table = 'course'
        verbose_name = 'Course'
        verbose_name_plural = 'Courses'
