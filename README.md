# Django Modular Entity & Mapping System

A modular Django REST Framework backend for managing **Vendors**, **Products**, **Courses**, **Certifications**, and their mappings — built using **APIView only** with full Swagger/ReDoc documentation.

---

## Project Structure

```
django_assignment/
├── core/                          # Project config (settings, urls, wsgi)
│   ├── base_models.py             # Abstract base models (TimeStampedModel, MasterModel, MappingModel)
│   └── utils.py                   # Shared utilities (get_object_or_404_custom, success_response, error_response)
│
├── vendor/                        # Master app
├── product/                       # Master app
├── course/                        # Master app
├── certification/                 # Master app
│
├── vendor_product_mapping/        # Mapping app
├── product_course_mapping/        # Mapping app
├── course_certification_mapping/  # Mapping app
│
├── manage.py
├── requirements.txt
└── README.md
```

Each app contains its own: `models.py`, `serializers.py`, `views.py`, `urls.py`, `admin.py`

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Django 4.2 | Web framework |
| Django REST Framework | API layer |
| APIView | All endpoints (no ViewSets/mixins) |
| drf-yasg | Swagger & ReDoc documentation |
| SQLite | Default database (swap to PostgreSQL for prod) |

---

## Setup Instructions

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd django_assignment
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# On Linux/macOS
source venv/bin/activate

# On Windows
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply migrations

```bash
python manage.py makemigrations vendor product course certification vendor_product_mapping product_course_mapping course_certification_mapping
python manage.py migrate
```

### 5. Create a superuser (for Django Admin)

```bash
python manage.py createsuperuser
```

### 6. Seed sample data

```bash
python manage.py seed_data
```

### 7. Run the development server

```bash
python manage.py runserver
```

---

## Installed Apps

```python
INSTALLED_APPS = [
    # ...django defaults...
    'rest_framework',
    'drf_yasg',

    # Master apps
    'vendor',
    'product',
    'course',
    'certification',

    # Mapping apps
    'vendor_product_mapping',
    'product_course_mapping',
    'course_certification_mapping',
]
```

---

## API Documentation

| URL | Description |
|-----|-------------|
| `/swagger/` | Swagger UI |
| `/redoc/` | ReDoc UI |
| `/swagger.json` | Raw OpenAPI JSON schema |
| `/admin/` | Django Admin |

---

## API Endpoints

### Master Entities

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/vendors/` | List all vendors |
| POST | `/api/vendors/` | Create vendor |
| GET | `/api/vendors/<id>/` | Retrieve vendor |
| PUT | `/api/vendors/<id>/` | Full update |
| PATCH | `/api/vendors/<id>/` | Partial update |
| DELETE | `/api/vendors/<id>/` | Soft delete |

*(Same pattern for `/api/products/`, `/api/courses/`, `/api/certifications/`)*

### Mapping Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/vendor-product-mappings/` | List mappings |
| POST | `/api/vendor-product-mappings/` | Create mapping |
| GET | `/api/vendor-product-mappings/<id>/` | Retrieve |
| PUT | `/api/vendor-product-mappings/<id>/` | Full update |
| PATCH | `/api/vendor-product-mappings/<id>/` | Partial update |
| DELETE | `/api/vendor-product-mappings/<id>/` | Soft delete |

*(Same pattern for `/api/product-course-mappings/`, `/api/course-certification-mappings/`)*

---

## Query Parameters / Filtering

| Endpoint | Filter Params |
|----------|--------------|
| `/api/vendors/` | `?is_active=true` |
| `/api/products/` | `?is_active=true`, `?vendor_id=1` |
| `/api/courses/` | `?is_active=true`, `?product_id=2` |
| `/api/certifications/` | `?is_active=true`, `?course_id=3` |
| `/api/vendor-product-mappings/` | `?vendor_id=1`, `?product_id=2`, `?is_active=true`, `?primary_mapping=true` |
| `/api/product-course-mappings/` | `?product_id=1`, `?course_id=2`, `?is_active=true`, `?primary_mapping=true` |
| `/api/course-certification-mappings/` | `?course_id=1`, `?certification_id=2`, `?is_active=true`, `?primary_mapping=true` |

---

## Validation Rules

- **Unique code** — Each master entity (Vendor, Product, Course, Certification) must have a unique `code` field.
- **Duplicate mapping prevention** — The same parent-child pair cannot be mapped twice (enforced at DB level via `unique_together` and at serializer level).
- **Single primary mapping** — Only one `primary_mapping=True` is allowed per parent entity. For example, a vendor can only have one primary product.
- **Soft delete** — `DELETE` endpoints set `is_active=False` rather than removing the record from the database.
- **FK validation** — DRF serializer ensures referenced foreign keys exist.

---

## API Usage Examples

### Create a Vendor

```bash
curl -X POST http://127.0.0.1:8000/api/vendors/ \
  -H "Content-Type: application/json" \
  -d '{"name": "My Vendor", "code": "VND010", "description": "A test vendor"}'
```

### Create a Vendor-Product Mapping

```bash
curl -X POST http://127.0.0.1:8000/api/vendor-product-mappings/ \
  -H "Content-Type: application/json" \
  -d '{"vendor": 1, "product": 1, "primary_mapping": true}'
```

### Filter products by vendor

```bash
curl http://127.0.0.1:8000/api/products/?vendor_id=1
```

### Filter courses by product

```bash
curl http://127.0.0.1:8000/api/courses/?product_id=2
```

---

## Bonus Features Implemented

- ✅ Soft delete via `is_active` flag
- ✅ Nested response (e.g. `vendor_detail`, `product_detail` in mapping responses)
- ✅ Shared abstract base models (`MasterModel`, `MappingModel`, `TimeStampedModel`)
- ✅ Custom utility functions (`get_object_or_404_custom`, `success_response`, `error_response`)
- ✅ Seed data management command (`python manage.py seed_data`)
- ✅ Django Admin registered for all models
