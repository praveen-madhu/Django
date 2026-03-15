from django.core.management.base import BaseCommand
from vendor.models import Vendor
from product.models import Product
from course.models import Course
from certification.models import Certification
from vendor_product_mapping.models import VendorProductMapping
from product_course_mapping.models import ProductCourseMapping
from course_certification_mapping.models import CourseCertificationMapping


class Command(BaseCommand):
    help = 'Seeds the database with sample data for all master entities and mappings.'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.MIGRATE_HEADING('🌱 Seeding database...'))

        # --- Vendors ---
        v1, _ = Vendor.objects.get_or_create(code='VND001', defaults={'name': 'Alpha Vendor', 'description': 'Top tier vendor'})
        v2, _ = Vendor.objects.get_or_create(code='VND002', defaults={'name': 'Beta Supplies', 'description': 'Reliable supplier'})
        v3, _ = Vendor.objects.get_or_create(code='VND003', defaults={'name': 'Gamma Corp', 'description': 'Bulk provider'})
        self.stdout.write(self.style.SUCCESS('  ✔ Vendors created'))

        # --- Products ---
        p1, _ = Product.objects.get_or_create(code='PRD001', defaults={'name': 'Product Alpha', 'description': 'First product'})
        p2, _ = Product.objects.get_or_create(code='PRD002', defaults={'name': 'Product Beta', 'description': 'Second product'})
        p3, _ = Product.objects.get_or_create(code='PRD003', defaults={'name': 'Product Gamma', 'description': 'Third product'})
        self.stdout.write(self.style.SUCCESS('  ✔ Products created'))

        # --- Courses ---
        c1, _ = Course.objects.get_or_create(code='CRS001', defaults={'name': 'Intro to Django', 'description': 'Beginner Django course'})
        c2, _ = Course.objects.get_or_create(code='CRS002', defaults={'name': 'Advanced DRF', 'description': 'Deep dive into DRF'})
        c3, _ = Course.objects.get_or_create(code='CRS003', defaults={'name': 'Python Fundamentals', 'description': 'Core Python skills'})
        self.stdout.write(self.style.SUCCESS('  ✔ Courses created'))

        # --- Certifications ---
        cert1, _ = Certification.objects.get_or_create(code='CRT001', defaults={'name': 'Django Developer', 'description': 'Certified Django Dev'})
        cert2, _ = Certification.objects.get_or_create(code='CRT002', defaults={'name': 'DRF Specialist', 'description': 'Expert in DRF'})
        cert3, _ = Certification.objects.get_or_create(code='CRT003', defaults={'name': 'Python Associate', 'description': 'Python certified'})
        self.stdout.write(self.style.SUCCESS('  ✔ Certifications created'))

        # --- Vendor → Product Mappings ---
        VendorProductMapping.objects.get_or_create(vendor=v1, product=p1, defaults={'primary_mapping': True})
        VendorProductMapping.objects.get_or_create(vendor=v1, product=p2, defaults={'primary_mapping': False})
        VendorProductMapping.objects.get_or_create(vendor=v2, product=p2, defaults={'primary_mapping': True})
        VendorProductMapping.objects.get_or_create(vendor=v3, product=p3, defaults={'primary_mapping': True})
        self.stdout.write(self.style.SUCCESS('  ✔ Vendor-Product mappings created'))

        # --- Product → Course Mappings ---
        ProductCourseMapping.objects.get_or_create(product=p1, course=c1, defaults={'primary_mapping': True})
        ProductCourseMapping.objects.get_or_create(product=p1, course=c3, defaults={'primary_mapping': False})
        ProductCourseMapping.objects.get_or_create(product=p2, course=c2, defaults={'primary_mapping': True})
        ProductCourseMapping.objects.get_or_create(product=p3, course=c3, defaults={'primary_mapping': True})
        self.stdout.write(self.style.SUCCESS('  ✔ Product-Course mappings created'))

        # --- Course → Certification Mappings ---
        CourseCertificationMapping.objects.get_or_create(course=c1, certification=cert1, defaults={'primary_mapping': True})
        CourseCertificationMapping.objects.get_or_create(course=c2, certification=cert2, defaults={'primary_mapping': True})
        CourseCertificationMapping.objects.get_or_create(course=c3, certification=cert3, defaults={'primary_mapping': True})
        self.stdout.write(self.style.SUCCESS('  ✔ Course-Certification mappings created'))

        self.stdout.write(self.style.SUCCESS('\n✅ Database seeded successfully!'))
