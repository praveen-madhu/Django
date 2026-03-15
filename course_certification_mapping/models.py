from django.db import models
from core.base_models import MappingModel
from course.models import Course
from certification.models import Certification


class CourseCertificationMapping(MappingModel):
    """
    Maps a Course to a Certification.
    - A course-certification pair must be unique.
    - Only one primary_mapping=True allowed per course.
    """
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='coursecertificationmapping')
    certification = models.ForeignKey(Certification, on_delete=models.CASCADE, related_name='coursecertificationmapping')

    class Meta(MappingModel.Meta):
        db_table = 'course_certification_mapping'
        verbose_name = 'Course-Certification Mapping'
        verbose_name_plural = 'Course-Certification Mappings'
        unique_together = [('course', 'certification')]

    def __str__(self):
        return f"{self.course.name} → {self.certification.name}"
