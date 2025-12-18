# Django Application

A simple Django web application ready to run locally.

## Setup Instructions

1. **Install Python** (3.8 or higher)
   Make sure Python is installed on your system.

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser** (optional, for admin access)
   ```bash
   python manage.py createsuperuser
   ```

7. **Start the development server**
   ```bash
   python manage.py runserver
   ```

8. **Open your browser**
   Visit `http://127.0.0.1:8000/` to see your application.
   Visit `http://127.0.0.1:8000/admin` to access the admin panel.

## Project Structure

- `myproject/` - Main project configuration
- `home/` - Sample Django app with a homepage
- `manage.py` - Django management script
- `requirements.txt` - Python dependencies

## Next Steps

- Add more apps using `python manage.py startapp appname`
- Create models in `models.py` and run migrations
- Add views and templates for your pages
- Customize the admin interface in `admin.py`
