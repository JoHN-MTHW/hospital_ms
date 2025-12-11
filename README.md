# Hospital Management System (HMS)

A Django-based Hospital Management System for managing appointments, patients, staff, and facilities.

## Features
- **Appointment Scheduling**: Schedule, edit, and delete appointments with validation logic.
- **Patient Management**: Manage patient records with deduplication logic.
- **Staff Management**: Manage doctors and other staff usage.
- **Facility Management**: Manage hospital facilities.
- **Optimized Performance**: 
    - Database indexing for fast lookups.
    - Query optimization using `select_related`.
    - Pagination for large datasets.

## Setup
1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies (django).
4. Run migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
5. Run the server:
   ```bash
   python manage.py runserver
   ```
