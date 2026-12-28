# Media Review System

A command-line-based Media Review System developed using Python, SQLite and Redis. Users can register, authenticate, review movies, web shows and songs, manage favourites, receive notifications and get personalized recommendations.

## Features

### 1. User Management
- User registration and login.
- Password hashing and verification.
- Session-based authentication.
- Logout functionality.

### 2. Media Management
- Add movies, web shows and songs.
- Display available media.
- Search media by title.
- Display top-rated media.

### 3. Review Management
- Submit individual reviews.
- Submit bulk reviews using CSV files.
- Rating validation from 1 to 5.
- View reviews and average ratings.

### 4. Redis Caching
- Cache frequently accessed reviews.
- Cache average ratings.
- Cache expiration using TTL.
- Cache invalidation after new reviews.
- Database fallback when Redis is unavailable.

### 5. Concurrency
- Multithreading using ThreadPoolExecutor.
- Multiple independent CLI processes.
- SQLite WAL mode.
- Database busy timeout and retry handling.

### 6. Design Patterns
- **Factory Pattern:** Creates different media objects.
- **Observer Pattern:** Generates notifications when reviews are submitted for favourited media.

### 7. Additional Features
- Favourite and unfavourite media.
- Personalized genre-based recommendations.
- Notifications for favourite media.
- Bulk review submission.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| SQLite | Persistent database |
| Redis | Caching |
| Docker | Redis container |
| ThreadPoolExecutor | Multithreading |
| Subprocess | Multi-process testing |
| Argparse | CLI argument handling |
| Unittest | Automated testing |
| Git | Version control |

## Project Structure

```text
Media_Review_System/
│
├── database/
│   └── db_manager.py
│
├── models/
│   ├── media.py
│   ├── movie.py
│   ├── web_show.py
│   └── song.py
│
├── patterns/
│   ├── media_factory.py
│   └── observer.py
│
├── services/
│   ├── user_service.py
│   ├── media_service.py
│   ├── review_service.py
│   ├── cache_service.py
│   ├── auth_service.py
│   ├── notification_service.py
│   ├── favorite_service.py
│   ├── recommendation_service.py
│   └── bulk_review_service.py
│
├── tests/
│   ├── test_db.py
│   ├── test_media.py
│   ├── test_user.py
│   ├── test_review.py
│   ├── test_redis.py
│   ├── test_cache.py
│   ├── test_concurrency.py
│   ├── test_multiprocess.py
│   ├── test_auth.py
│   ├── test_notification.py
│   └── test_recommendation.py
│
├── data/
│   └── reviews.csv
│
├── media_review.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd Media_Review_System
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start Redis using Docker

```bash
docker run -d --name redis -p 6379:6379 redis:latest
```

If the Redis container already exists:

```bash
docker start redis
```

### 5. Initialize the database

```bash
python -c "from database.db_manager import initialize_database; initialize_database()"
```

## CLI Usage

### Authentication

```bash
python media_review.py --register
python media_review.py --login
python media_review.py --logout
```

### Media Management

```bash
python media_review.py --list

python media_review.py --add-media "Interstellar" movie "Sci-Fi"

python media_review.py --search "Inception"

python media_review.py --top-rated
```

### Review Management

```bash
python media_review.py --review 1 5 "Excellent movie!"

python media_review.py --bulk-review data/reviews.csv
```

CSV format:

```csv
media_id,rating,comment
1,5,Excellent movie
2,4,Good series
3,5,Great song
```

### Favourites

```bash
python media_review.py --favorite 1

python media_review.py --unfavorite 1
```

### Recommendations and Notifications

```bash
python media_review.py --recommend

python media_review.py --notification
```

Protected commands require login.

## Running Tests

Run the complete test suite:

```bash
python -m unittest discover -s tests -v
```

Run individual test modules:

```bash
python -m unittest tests.test_auth -v

python -m unittest tests.test_cache -v

python -m unittest tests.test_concurrency -v

python -m unittest tests.test_multiprocess -v
```

## Design Decisions

### Factory Pattern

The Factory Pattern creates the appropriate media object based on the supplied media type. It avoids spreading object-creation logic throughout the application.

### Observer Pattern

The Observer Pattern connects review submission with notification generation. When a review is submitted, the notification observer identifies users who have favourited that media and creates notifications for them.

### Redis Cache-Aside Strategy

The application first checks Redis for frequently requested review information. If the data is unavailable in Redis, it fetches the information from SQLite and stores it in the cache.

### Concurrency

SQLite WAL mode allows concurrent readers while maintaining a single writer at a time. Busy timeouts and retry handling help manage temporary write contention.

## Testing Results

The project has successfully passed 22 automated tests, including:

- Authentication tests.
- Database tests.
- Redis caching tests.
- Review validation tests.
- Thread concurrency tests.
- Separate-process concurrency tests.
- Notification tests.
- Recommendation tests.

## Future Improvements

- Add pagination for media and reviews.
- Add improved recommendation algorithms.
- Introduce a graphical user interface.
- Add stronger production-grade authentication and session storage.
- Improve automated test isolation and reporting.

## Author

Developed as a Python database and software engineering project.