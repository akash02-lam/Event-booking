# Event Ticket Booking System

A full-stack event ticket booking application built with **Django REST Framework** and **React**. Users can browse upcoming events, book tickets, view their bookings, and cancel bookings. Administrators can create, update, delete events, and add ticket availability.

## Features

### User Features
- User registration and login.
- JWT-based authentication.
- Browse upcoming events.
- Search events by name, venue, category, date, and ticket price.
- Book one or more tickets.
- View personal bookings.
- Cancel bookings subject to cancellation rules.

### Admin Features
- Create new events.
- Update existing events.
- Delete events.
- Add seats to existing events.
- Admin-only event management.

### Booking Rules
- Ticket quantity must be at least one.
- Bookings cannot be made for past events.
- Booking is rejected when insufficient seats are available.
- Total price is calculated when the booking is created.
- Only the booking owner can cancel it.
- Cancelled bookings restore ticket availability.
- A booking cannot be cancelled twice or after the event starts.

## Technology Stack

**Backend**
- Python
- Django
- Django REST Framework
- Django REST Framework Simple JWT
- SQLite

**Frontend**
- React
- Vite
- Tailwind CSS
- Axios

## Project Structure

```text

Event-booking/
│
├── accounts/
│   ├── migrations/
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── bookings/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── events/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── config/
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── api.js
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
├── prompts/
├── screenshots/
├── .gitignore
├── README.md
├── AI_Usage_Reflection.md
├── requirements.txt
└── manage.py

```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/akash02-lam/Event-booking.git
cd Event-booking
```

### 2. Set up the Python environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install backend dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply database migrations

```bash
python manage.py migrate
```

### 5. Create an administrator account

```bash
python manage.py createsuperuser
```

### 6. Start the Django server

```bash
python manage.py runserver
```

Backend runs at `http://127.0.0.1:8000/`.

### 7. Start the React frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at `http://localhost:5173/`.

## API Endpoints

### Authentication

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/accounts/register/` | Register user |
| POST | `/api/token/` | Login and obtain JWT tokens |
| POST | `/api/token/refresh/` | Refresh access token |

### Events

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/events/` | List upcoming events |
| POST | `/api/events/` | Create event (admin) |
| GET | `/api/events/search/` | Search events |
| PUT | `/api/events/{id}/` | Update event (admin) |
| DELETE | `/api/events/{id}/` | Delete event (admin) |
| POST | `/api/events/{id}/add-seats/` | Add seats (admin) |

### Bookings

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/bookings/` | Create booking |
| GET | `/api/bookings/my-bookings/` | View personal bookings |
| POST | `/api/bookings/{id}/cancel/` | Cancel booking |

## Running Tests

Run the backend test suite:

```bash
python manage.py test
```

**Latest test result:** 33 tests passed.

## Database

The application uses SQLite for persistent data storage.

## My AI Usage

### AI Tool Used
- ChatGPT (OpenAI)

### How I Used AI
I used ChatGPT as a development assistant throughout this project.

- **Backend:** Used it to understand Django REST Framework, serializers, API views, JWT authentication, and booking logic.
- **Testing:** Used it to understand test-driven development, prepare test cases, and debug failing tests.
- **Frontend:** Used it to understand React components, JSX, Tailwind CSS, Axios, and frontend-backend integration.
- **Debugging:** Shared error messages and reviewed suggested solutions to resolve implementation issues.
- **Documentation:** Used assistance to organize the README and project documentation.

### Reflection
AI assistance helped me understand unfamiliar concepts, troubleshoot errors, and work more efficiently. I reviewed and tested suggested code in my development environment rather than relying on unverified outputs.

This project improved my understanding of full-stack development, API integration, authentication, database operations, and automated testing. I also learned the importance of verifying AI-generated suggestions before using them in a project.

## Author

**Aakash Lama**

GitHub: https://github.com/akash02-lam

