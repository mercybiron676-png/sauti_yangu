# Sauti Yangu – GBV Support and Awareness Platform

## About the Project

**Sauti Yangu** is a web-based platform designed to support women and survivors of Gender-Based Violence (GBV), particularly in Kisii County, Kenya, and surrounding areas.

The platform provides access to helpful resources, support information, and reporting services. It also provides an optional M-Pesa donation feature to allow users to contribute towards supporting the initiative.

Our goal is to promote awareness, improve access to support services, and give women a platform where their voices can be heard.

## Live Website

- **Frontend:** https://sauti-web.onrender.com
- **Backend:** https://sauti-yangu-backend.onrender.com

## Key Features

- **Resource Access:** Provides information and resources related to GBV support.
- **USSD Integration:** Supports access to services through a USSD interface.
- **M-Pesa Donations:** Allows users to make optional donations using Safaricom M-Pesa.
- **Responsive Design:** Designed to work on desktops, tablets, and mobile devices.
- **Support Information:** Promotes awareness and access to relevant support services.

## Technologies Used

### Frontend
- React.js
- JavaScript
- HTML5
- CSS3
- Bootstrap

### Backend
- Python
- Django
- Django REST Framework

### Integrations and Services
- Safaricom Daraja API – M-Pesa integration
- Africa's Talking API – USSD integration
- PostgreSQL – Database
- Render – Deployment and hosting
- Git and GitHub – Version control

## Project Structure

```text
sauti_yangu/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── ussd/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── sauti-web/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   └── api.js
│   ├── public/
│   ├── package.json
│   └── index.html
│
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/mercybiron676-png/sauti_yangu.git
```

### 2. Navigate to the Project

```bash
cd sauti_yangu
```

### 3. Set Up the Backend

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run database migrations:

```bash
python manage.py migrate
```

Start the Django development server:

```bash
python manage.py runserver
```

### 4. Set Up the Frontend

Open another terminal:

```bash
cd sauti-web
```

Install frontend dependencies:

```bash
npm install
```

Start the frontend:

```bash
npm run dev
```

## Environment Variables

Sensitive credentials should be stored in environment variables and must never be committed to GitHub.

Examples of backend configuration include:

- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG`
- `DATABASE_URL`
- `ALLOWED_HOSTS`
- `CORS_ORIGINS`
- `CSRF_ORIGINS`
- M-Pesa Daraja API credentials
- Africa's Talking API credentials

Refer to the relevant service documentation when configuring API credentials.

## Security and Privacy

- API credentials should not be exposed in frontend code.
- Users should not share their passwords or payment PINs with the platform.
- Donations are optional.
- Help and reporting services should remain accessible without making a donation.

## Future Improvements

- Expand the available support resources.
- Improve USSD accessibility.
- Enhance user feedback and reporting features.
- Improve administrative resource management.
- Add more support organizations and service providers.

## Author

Developed as a web development project by **Mercy Kerubo Nyangau**.

## Acknowledgements

Special appreciation to the organizations and technology providers working to improve access to support services and promote awareness of Gender-Based Violence.

---

**Sauti Yangu – Your Voice Matters.**
