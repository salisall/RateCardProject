# SLC Project Management API

A comprehensive FastAPI backend for the SLC Project Management System, providing full CRUD operations for projects, materials, equipment, labor management, and more.

## 🚀 Features

### Core Functionality
- **Project Management**: Create, read, update, delete projects with full lifecycle tracking
- **Inventory Management**: Materials and equipment with search and filtering
- **Labor Management**: State-based labor rates with automatic calculations
- **Cost Calculation**: Real-time project cost calculations with breakdowns
- **User Management**: Role-based access control (Admin/User)
- **Notification System**: Real-time notifications for price changes, deadlines, and alerts
- **Audit Logging**: Complete audit trail for all system changes
- **Dashboard Analytics**: Comprehensive statistics and reporting

### Advanced Features
- **State-based Pricing**: Labor rates adjusted by Australian states (NSW, VIC, QLD, NT)
- **Price Change Tracking**: Automatic logging of all price modifications
- **Project Components**: Materials, equipment, labor, and external costs
- **Custom Tasks**: Support for custom project tasks with labor calculations
- **System Configuration**: Configurable system parameters
- **Search & Filtering**: Advanced search across all entities
- **Pagination**: Efficient data loading with pagination support

## 🏗️ Database Schema

### Core Entities

#### Users
- User authentication and role management
- Admin and User roles with different permissions

#### Projects
- Complete project lifecycle management
- Budget tracking and cost calculations
- Status and priority management
- Manager assignment

#### Materials
- Inventory management with pricing
- Custom materials support for tasks
- Search and filtering capabilities

#### Equipment
- Equipment catalog with categories
- Pricing and availability tracking
- Site-specific equipment management

#### Labour Roles
- State-based labor rates
- Multiple labor types (Normal, OT, Site visit, etc.)
- Automatic rate calculations with state adjustments

#### Project Components
- **Project Materials**: Materials assigned to projects with quantities
- **Project Equipment**: Equipment assigned to projects with quantities
- **Project Labor**: Labor assignments with state-specific rates
- **Project Tasks**: Custom tasks and milestones
- **Project External Costs**: Crane fees, risk rates, and other external costs

#### Notifications
- Real-time notification system
- Multiple notification types and severity levels
- User-specific notifications

#### Audit & Logging
- **Price Change Logs**: Track all price modifications
- **Audit Logs**: Complete system activity tracking
- **System Config**: Configurable system parameters

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8+
- PostgreSQL 12+
- pip or poetry

### 1. Clone and Setup
```bash
cd fastapi-backend
pip install -r requirements.txt
```

### 2. Environment Configuration
Create a `.env` file in the `fastapi-backend` directory:
```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/postgres
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 3. Database Setup
```bash
# Create database (if not exists)
createdb postgres

# Run migrations (if using Alembic)
alembic upgrade head

# Or create tables directly
python -c "from database import engine; from models import Base; Base.metadata.create_all(bind=engine)"
```

### 4. Seed Database
```bash
python seed_data.py
```

### 5. Start the Server
```bash
# Development
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Production
uvicorn main:app --host 0.0.0.0 --port 8000
```

## 📚 API Documentation

### Base URL
- Development: `http://localhost:8000`
- API Docs: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Authentication
The API uses Bearer token authentication. Include the token in the Authorization header:
```
Authorization: Bearer <your-token>
```

### Key Endpoints

#### Projects
- `GET /projects` - List all projects with filtering
- `POST /projects` - Create new project
- `GET /projects/{id}` - Get project details
- `PUT /projects/{id}` - Update project
- `DELETE /projects/{id}` - Delete project
- `GET /projects/{id}/totals` - Get project cost breakdown

#### Materials
- `GET /materials` - List materials with search
- `POST /materials` - Create new material
- `PUT /materials/{id}` - Update material
- `DELETE /materials/{id}` - Delete material

#### Equipment
- `GET /equipment` - List equipment with search
- `POST /equipment` - Create new equipment
- `PUT /equipment/{id}` - Update equipment
- `DELETE /equipment/{id}` - Delete equipment

#### Labour Roles
- `GET /labour-roles` - List labor roles by state
- `POST /labour-roles` - Create new labor role
- `PUT /labour-roles/{id}` - Update labor role
- `GET /labour-roles/rate/{type}/{state}` - Get effective rate

#### Project Components
- `POST /projects/{id}/materials` - Add material to project
- `POST /projects/{id}/equipment` - Add equipment to project
- `POST /projects/{id}/labor` - Add labor to project
- `DELETE /projects/{id}/materials/{material_id}` - Remove material
- `DELETE /projects/{id}/equipment/{equipment_id}` - Remove equipment
- `DELETE /projects/{id}/labor/{labor_id}` - Remove labor

#### Notifications
- `GET /notifications` - Get user notifications
- `GET /notifications/unread` - Get unread notifications
- `POST /notifications` - Create notification
- `PUT /notifications/{id}/read` - Mark as read

#### Dashboard
- `GET /dashboard/stats` - Get dashboard statistics

## 🔧 Configuration

### System Configuration
The system supports configurable parameters via the `/config` endpoints:

- `default_risk_rate`: Default risk rate percentage (default: 10%)
- `crane_fee_enabled`: Enable crane fee option (default: true)
- `max_project_budget`: Maximum project budget (default: 1,000,000)
- `notification_retention_days`: Notification retention (default: 30 days)
- `audit_log_retention_days`: Audit log retention (default: 365 days)

### State-based Labor Rates
Labor rates are configured per state with automatic adjustments:

- **NSW, VIC, QLD**: Standard rates
- **NT**: OT rates are 10% cheaper than other states
- **State Adjustment**: Multiplier for future rate changes

## 📊 Data Models

### Project Cost Calculation
Projects automatically calculate totals from:
1. **Materials Total**: Sum of (quantity × unit_price) for all project materials
2. **Equipment Total**: Sum of (quantity × unit_price) for all project equipment
3. **Labor Total**: Sum of (persons × hours × effective_rate) for all project labor
4. **External Costs**: Crane fees, risk rates, and other external costs
5. **Grand Total**: Sum of all above components

### Labor Rate Calculation
Effective labor rates are calculated as:
```
effective_rate = base_rate × state_adjustment
```

Where:
- `base_rate`: Cost per person from labour_roles table
- `state_adjustment`: State-specific multiplier (default: 1.0)

## 🔍 Search & Filtering

### Project Filtering
Projects support filtering by:
- Search term (name, description)
- Status (planning, in_progress, completed, etc.)
- Priority (low, medium, high, urgent)
- Manager ID
- Category
- Date ranges
- Budget ranges

### Material/Equipment Search
- Search by ID, part number, name, or description
- Category filtering
- Site-specific filtering

## 📈 Monitoring & Logging

### Audit Logging
All system changes are logged with:
- User who made the change
- Action performed
- Entity type and ID
- Old and new values
- Timestamp and IP address

### Price Change Tracking
Price changes are automatically tracked for:
- Materials
- Equipment
- Labor roles

### Health Monitoring
- Health check endpoint: `GET /health`
- Database connectivity monitoring
- System status reporting

## 🚀 Deployment

### Docker Deployment
```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Environment Variables
```env
DATABASE_URL=postgresql://user:password@host:port/database
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
```

## 🧪 Testing

```bash
# Run tests
pytest

# Run with coverage
pytest --cov=.

# Run specific test file
pytest tests/test_projects.py
```

## 📝 API Examples

### Create a Project
```bash
curl -X POST "http://localhost:8000/projects" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Office Building Construction",
    "description": "Construction of new office building",
    "manager_id": "user-id",
    "category": "Construction",
    "budget": 500000,
    "start_date": "2024-01-01T00:00:00Z",
    "end_date": "2024-12-31T00:00:00Z"
  }'
```

### Add Material to Project
```bash
curl -X POST "http://localhost:8000/projects/{project_id}/materials" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "material_id": "M01",
    "quantity": 2,
    "unit_price": 4545.45,
    "total_price": 9090.90
  }'
```

### Get Labor Rate
```bash
curl "http://localhost:8000/labour-roles/rate/Labour%20Normal/NSW"
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Support

For support and questions:
- Create an issue in the repository
- Check the API documentation at `/docs`
- Review the database schema in `models.py`

---

**Built with FastAPI, SQLAlchemy, and PostgreSQL for the SLC Project Management System.**