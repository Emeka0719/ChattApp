# Django Real-Time Chat Application

This repository contains a full-stack real-time chat application built with Django, Django Channels, and WebSockets. It features custom user authentication, persistent message storage, and REST API integration capabilities.

## Features

* **Real-Time Messaging:** Utilizes Django Channels and WebSockets (`ws/chat/`) for instant, asynchronous message delivery without page reloads.
* **Custom User Authentication:** Extended Django `AbstractUser` model to include custom fields for `age` and `gender`.
* **Persistent Chat History:** Messages are asynchronously saved to the database and associated with the authenticated user.
* **User Registration & Login:** Built-in forms and views for user sign-up and secure authentication.
* **API Ready:** Includes Django REST Framework serializers for user data extraction and future API expansion.

## Technologies Used

* **Backend:** Python, Django
* **WebSockets:** Django Channels, ASGI (Daphne)
* **Database:** SQLite (Development)
* **API:** Django REST Framework

## Project Structure

* `manage.py`: Django's command-line utility for administrative tasks.
* `My_project/`: The core project settings directory.
    * `settings.py`: Contains standard Django settings, `CHANNEL_LAYERS` config, and REST framework setups.
    * `asgi.py`: ASGI configuration for routing HTTP and WebSocket traffic.
    * `urls.py`: Main URL routing for the project.
* `Chatapp/`: The main application handling chat and users.
    * `models.py`: Database schema definitions for `CustomUser` and `Message`.
    * `consumers.py`: WebSocket consumers handling real-time connections, disconnections, and asynchronous database writes.
    * `routing.py`: ASGI routing configuration for WebSocket endpoints.
    * `forms.py`: Custom user creation and authentication forms.
    * `serializers.py`: REST framework serializers.
    * `views.py`: Handles rendering the chat room and login pages.

## Installation and Setup

**1. Clone the repository**
```bash
git clone <your-repository-url>
cd <your-repository-directory>
```

**2. Create and activate a virtual environment**
```bash
python -m venv venv
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Apply database migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

**5. Start the development server**
```bash
python manage.py runserver
```

## Usage

Once the server is running, navigate to `http://127.0.0.1:8000/` to log in or register. Upon authenticating, you can join the chat room where WebSocket connections route through `ws/chat/` to enable real-time messaging.
