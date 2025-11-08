# Contributing to Network Reach

Thank you for your interest in contributing to Network Reach!

## Development Setup

### Prerequisites
- Python 3.11+
- Node.js 18+
- Docker & Docker Compose (for local development)
- Git

### Local Setup

1. **Clone the repository**
```bash
git clone <repo-url>
cd network-reach
```

2. **Start services with Docker Compose**
```bash
docker-compose up -d
```

This starts:
- PostgreSQL on port 5432
- Redis on port 6379
- Neo4j on port 7474 (web UI) and 7687 (bolt)
- Backend API on port 8000
- Frontend on port 3000

3. **Backend setup (without Docker)**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your settings
uvicorn app.main:app --reload
```

4. **Frontend setup (without Docker)**
```bash
cd frontend
npm install
cp .env.example .env.local
# Edit .env.local with your settings
npm run dev
```

5. **Access the application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Neo4j Browser: http://localhost:7474

## Project Structure

```
network-reach/
├── backend/
│   ├── app/
│   │   ├── api/          # API route handlers
│   │   ├── core/         # Config, database, etc.
│   │   ├── models/       # Database models
│   │   ├── services/     # Business logic
│   │   └── tasks/        # Background tasks
│   ├── tests/
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── app/          # Next.js pages
│   │   ├── components/   # React components
│   │   ├── lib/          # Utilities
│   │   └── hooks/        # Custom hooks
│   └── package.json
├── docs/                 # Documentation
└── docker-compose.yml
```

## Development Workflow

### 1. Create a Feature Branch
```bash
git checkout -b feature/your-feature-name
```

### 2. Make Your Changes
- Write clean, readable code
- Follow existing code style
- Add tests for new features
- Update documentation as needed

### 3. Run Tests
```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

### 4. Commit Your Changes
```bash
git add .
git commit -m "feat: description of your changes"
```

We follow conventional commit messages:
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `style:` - Code style changes (formatting, etc.)
- `refactor:` - Code refactoring
- `test:` - Adding tests
- `chore:` - Maintenance tasks

### 5. Push and Create PR
```bash
git push origin feature/your-feature-name
```

Then create a pull request on GitHub.

## Code Style

### Python (Backend)
- Follow PEP 8
- Use type hints
- Maximum line length: 100 characters
- Use Black for formatting: `black .`
- Use isort for imports: `isort .`

### TypeScript (Frontend)
- Use Prettier for formatting
- Follow Next.js conventions
- Use functional components with hooks
- Prefer named exports

## Testing

### Backend Tests
```bash
cd backend
pytest
pytest --cov=app  # With coverage
```

### Frontend Tests
```bash
cd frontend
npm test
npm run test:coverage
```

## Database Migrations

We use Alembic for database migrations.

### Create a migration
```bash
cd backend
alembic revision --autogenerate -m "description of changes"
```

### Apply migrations
```bash
alembic upgrade head
```

### Rollback migration
```bash
alembic downgrade -1
```

## Adding New Features

### New API Endpoint
1. Create route handler in `backend/app/api/`
2. Add business logic in `backend/app/services/`
3. Update models if needed in `backend/app/models/`
4. Add tests in `backend/tests/`
5. Update API documentation

### New UI Component
1. Create component in `frontend/src/components/`
2. Add to appropriate page in `frontend/src/app/`
3. Add tests
4. Update documentation

## Common Tasks

### Add a new data source integration
1. Create service in `backend/app/services/integrations/`
2. Add configuration in `backend/app/core/config.py`
3. Create background task in `backend/app/tasks/`
4. Add API endpoints for OAuth flow
5. Update frontend to trigger import

### Improve path-finding algorithm
1. Update `backend/app/services/path_finder.py`
2. Add tests with various network scenarios
3. Update scoring/ranking logic
4. Document changes in `docs/ARCHITECTURE.md`

## Questions?

- Open an issue for bugs or feature requests
- Start a discussion for questions or ideas
- Check existing documentation in `docs/`

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
