# Skin Disease Detection Project

This project is a Django application designed for skin disease detection. It includes user registration, login, image upload functionality, doctor suggestions based on uploaded images, and feedback management.

## Project Structure

```
skin-disease-detection/
├── manage.py
├── requirements.txt
├── README.md
├── skin_disease_detection/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── detection_app/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── tests.py
    ├── views.py
    ├── forms.py
    ├── urls.py
    ├── migrations/
    │   └── __init__.py
    └── templates/
        └── detection_app/
            ├── base.html
            ├── index.html
            ├── register.html
            ├── login.html
            ├── upload_image.html
            ├── doctor_suggestions.html
            └── feedback.html
```

## Setup Instructions

1. **Clone the repository**:
   ```
   git clone <repository-url>
   cd skin-disease-detection
   ```

2. **Create a virtual environment**:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies**:
   ```
   pip install -r requirements.txt
   ```

4. **Run migrations**:
   ```
   python manage.py migrate
   ```

5. **Run the development server**:
   ```
   python manage.py runserver
   ```

## Usage

- **User Registration**: Users can register by navigating to the registration page.
- **User Login**: Registered users can log in to access their dashboard.
- **Image Upload**: Users can upload images of skin conditions for analysis.
- **Doctor Suggestions**: Based on the uploaded images, users will receive suggestions for doctors.
- **Feedback Management**: Users can provide feedback on the service.

## Contributing

Contributions are welcome! Please submit a pull request or open an issue for any suggestions or improvements.