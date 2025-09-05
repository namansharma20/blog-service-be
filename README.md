# Blog Service Backend

A FastAPI-based backend service for a blog application with user management, posts, and comments.

## 🚀 Features

- **User Management**: User registration, authentication, and role-based access control
- **Blog Posts**: Create, read, update, and delete blog posts
- **Comments**: Comment system for blog posts
- **RESTful API**: Clean and intuitive API endpoints
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Migrations**: Alembic for database schema management
- **Security**: Password hashing and JWT authentication

## 🛠️ Tech Stack

- **Framework**: FastAPI
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy 2.0
- **Migrations**: Alembic
- **Authentication**: JWT with bcrypt
- **Validation**: Pydantic
- **Server**: Uvicorn

## 📋 Prerequisites

- Python 3.8+
- PostgreSQL
- pip or poetry

## 🚀 Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/namansharma20/blog-service-be.git
cd blog-service-be
```

### 2. Create virtual environment
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
```bash
# Copy the example environment file
cp env.example .env

# Edit .env with your actual values
# DATABASE_URL=postgresql://username:password@localhost:5432/blog_db
# SECRET_KEY=your-secret-key-here
```

### 5. Set up database
```bash
# Create PostgreSQL database
createdb blog_db

# Run migrations
alembic upgrade head
```

### 6. Run the application
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## 📚 API Documentation

Once the server is running, you can access:
- **Interactive API docs**: `http://localhost:8000/docs`
- **ReDoc documentation**: `http://localhost:8000/redoc`
- **OpenAPI schema**: `http://localhost:8000/openapi.json`

## 🗄️ Database Schema

### Users
- `id`: Primary key
- `username`: Unique username
- `email`: Unique email address
- `password_hash`: Hashed password
- `role`: User role (admin, author, reader)
- `created_at`: Account creation timestamp
- `updated_at`: Last update timestamp

### Posts
- `id`: Primary key
- `title`: Post title
- `content`: Post content
- `is_published`: Publication status
- `author_id`: Foreign key to users table
- `created_at`: Post creation timestamp
- `updated_at`: Last update timestamp

### Comments
- `id`: Primary key
- `content`: Comment content
- `post_id`: Foreign key to posts table
- `user_id`: Foreign key to users table
- `created_at`: Comment creation timestamp
- `updated_at`: Last update timestamp

## 🔐 Authentication

The API uses JWT tokens for authentication. To access protected endpoints:

1. Register a user or login
2. Include the JWT token in the Authorization header:
   ```
   Authorization: Bearer <your-jwt-token>
   ```

## 🧪 Testing

Run tests with pytest:
```bash
pytest
```

## 📝 Development

### Code Formatting
```bash
black .
```

### Linting
```bash
flake8 .
```

### Type Checking
```bash
mypy .
```

### Database Migrations
```bash
# Create a new migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head

# Rollback migrations
alembic downgrade -1
```

## 📁 Project Structure

```
blog-service-be/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── database.py          # Database configuration
│   ├── dependencies.py      # Dependency injection
│   ├── models/              # SQLAlchemy models
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── post.py
│   │   └── comment.py
│   ├── schemas/             # Pydantic schemas
│   │   ├── __init__.py
│   │   └── user.py
│   └── routers/             # API routes
│       ├── __init__.py
│       └── user.py
├── alembic/                 # Database migrations
├── requirements.txt          # Python dependencies
├── env.example              # Environment variables template
├── .gitignore               # Git ignore rules
└── README.md                # This file
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Support

If you encounter any issues or have questions, please open an issue on GitHub.
