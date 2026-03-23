# Quick Start Guide - FIWARE Warehouse Management

## Prerequisites

- Docker & Docker Compose installed
- Git (to clone the repository)
- ~2GB disk space for images

## Step 1: Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/practica2-fiware.git
cd practica2-fiware
```

## Step 2: Start Docker Compose

```bash
# Start all services (Orion, MongoDB, Tutorial, Flask app)
docker-compose up -d

# Wait 30 seconds for services to start
sleep 30

# Check status
docker-compose ps
```

## Step 3: Access Web Application

Open browser and navigate to:
- **Application**: http://localhost:5000
- **Orion Context Broker**: http://localhost:1026
- **Tutorial (Context Provider)**: http://localhost:3000

## Step 4: Initialize Sample Data

```bash
# Option A: Use Docker exec
docker exec fiware-warehouse-app python scripts/init_db.py

# Option B: Direct execution (if running locally)
python scripts/init_db.py
```

You should see output like:
```
✅ Created store: Madrid Central (store:1695725400000-abc123)
✅ Created employee: Juan García (employee:1695725401000-def456)
...
✅ Data initialization complete!
```

## Step 5: Test the Application

1. **Navigate to Home**: See dashboard with stats
2. **View Stores**: See map with warehouse locations
3. **Create Employee**: Click "Add Employee" button
4. **Create Product**: Click "Add Product" button
5. **Monitor Live Updates**: Changes appear in real-time via Socket.IO

## API Endpoints

### Employees
- `GET /api/employees` - List all
- `POST /api/employees` - Create new
- `GET /api/employees/<id>` - Get one
- `PATCH /api/employees/<id>` - Update
- `DELETE /api/employees/<id>` - Delete

### Stores
- `GET /api/stores` - List all
- `POST /api/stores` - Create new
- `GET /api/stores/<id>` - Get one
- `PATCH /api/stores/<id>` - Update
- `DELETE /api/stores/<id>` - Delete

### Products
- `GET /api/products` - List all
- `POST /api/products` - Create new
- `GET /api/products/<id>` - Get one
- `PATCH /api/products/<id>` - Update
- `DELETE /api/products/<id>` - Delete

### Health Check
- `GET /health` - Application health status
- `GET /` - Web interface

## Environment Variables

See `.env.example` for all available variables. Key ones:

```env
ORION_URL=http://orion:1026
MONGO_URL=mongodb://mongo-db:27017
TUTORIAL_URL=http://tutorial:3000
LOW_STOCK_THRESHOLD=10
```

## Troubleshooting

### Services won't start
```bash
# Check Docker Compose logs
docker-compose logs -f warehouse-app

# Rebuild images if needed
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

### Can't connect to Orion
```bash
# Check Orion status
docker exec fiware-orion curl http://localhost:1026/version

# Check networking
docker network ls
docker network inspect fiware_default
```

### No data appears
```bash
# Verify data initialization ran
docker logs fiware-warehouse-app | grep "Data initialization"

# Manually check Orion
curl http://localhost:1026/v2/entities?type=Store
```

### Socket.IO connection issues
```bash
# Check browser console (F12 → Console)
# Verify WebSocket support with:
curl http://localhost:5000/health
```

## Stopping Services

```bash
# Stop all containers
docker-compose stop

# Stop and remove (volumes persist with -v)
docker-compose down

# Remove everything including data
docker-compose down -v
```

## Development Mode

For local development without Docker:

```bash
# Create Python virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file from .env.example
cp .env.example .env
# Edit .env: Change ORION_URL=http://localhost:1026

# Run Flask app
python app/app.py
```

## Next Steps

1. **Read Documentation**: See [architecture.md](architecture.md) for technical details
2. **Understand Data Model**: See [data_model.md](data_model.md) for entity specifications
3. **Review Requirements**: See [PRD.md](PRD.md) for product requirements
4. **Git Workflow**: See [AGENTS.md](AGENTS.md) for GitHub Flow guidelines

## Support

For issues or questions:
- Check logs: `docker-compose logs -f`
- Review [README.md](README.md) for detailed documentation
- Check [AGENTS.md](AGENTS.md) for troubleshooting patterns
