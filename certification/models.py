from django.db import models
from core.base_models import MasterModel


class Certification(MasterModel):
    """
    Represents a certification entity.
    Inherits: name, code (unique), description, is_active, created_at, updated_at
    """

    class Meta(MasterModel.Meta):
        db_table = 'certification'
        verbose_name = 'Certification'
        verbose_name_plural = 'Certifications'
