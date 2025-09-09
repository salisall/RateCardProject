from sqlalchemy.orm import Session
from .database import SessionLocal, engine
from .models import Base, User, Material, Equipment, LabourRole, SystemConfig, UserRole, StateCode
from passlib.context import CryptContext
import uuid

# Create tables
Base.metadata.create_all(bind=engine)

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def seed_database():
    db = SessionLocal()
    
    try:
        # Check if data already exists
        if db.query(User).first():
            print("Database already seeded. Skipping...")
            return
        
        print("Seeding database...")
        
        # Create users
        users_data = [
            {
                "username": "admin",
                "email": "admin@slc.com",
                "password_hash": get_password_hash("admin123"),
                "role": UserRole.ADMIN
            },
            {
                "username": "manager1",
                "email": "manager1@slc.com",
                "password_hash": get_password_hash("manager123"),
                "role": UserRole.USER
            },
            {
                "username": "user1",
                "email": "user1@slc.com",
                "password_hash": get_password_hash("user123"),
                "role": UserRole.USER
            }
        ]
        
        for user_data in users_data:
            user = User(**user_data)
            db.add(user)
        
        db.commit()
        print("✓ Users created")
        
        # Create materials
        materials_data = [
            {
                "id": "M01",
                "sales_part_no": "10-DG094",
                "description": "10kVA Perkins Enclosed Generator (Elcos)",
                "site": "3DT01",
                "price": 4545.45,
                "image_url": None,
                "is_custom": False
            },
            {
                "id": "M02",
                "sales_part_no": "10-DG095",
                "description": "10kVA Perkins Enclosed Generator (Elcos)",
                "site": "3DT01",
                "price": 4545.45,
                "image_url": None,
                "is_custom": False
            },
            {
                "id": "M03",
                "sales_part_no": "20-DG096",
                "description": "20kVA Perkins Enclosed Generator (Elcos)",
                "site": "3DT01",
                "price": 6500.00,
                "image_url": None,
                "is_custom": False
            },
            {
                "id": "M04",
                "sales_part_no": "UPS-5KVA",
                "description": "5kVA UPS System with Battery Backup",
                "site": "3DT01",
                "price": 3200.00,
                "image_url": None,
                "is_custom": False
            },
            {
                "id": "M05",
                "sales_part_no": "UPS-10KVA",
                "description": "10kVA UPS System with Battery Backup",
                "site": "3DT01",
                "price": 4800.00,
                "image_url": None,
                "is_custom": False
            },
            {
                "id": "M06",
                "sales_part_no": "CABLE-POWER-16MM",
                "description": "16mm² Power Cable (per meter)",
                "site": "3DT01",
                "price": 25.50,
                "image_url": None,
                "is_custom": False
            },
            {
                "id": "M07",
                "sales_part_no": "CABLE-POWER-25MM",
                "description": "25mm² Power Cable (per meter)",
                "site": "3DT01",
                "price": 35.75,
                "image_url": None,
                "is_custom": False
            },
            {
                "id": "M08",
                "sales_part_no": "PANEL-MAIN-100A",
                "description": "100A Main Distribution Panel",
                "site": "3DT01",
                "price": 1200.00,
                "image_url": None,
                "is_custom": False
            },
            {
                "id": "M09",
                "sales_part_no": "PANEL-SUB-63A",
                "description": "63A Sub Distribution Panel",
                "site": "3DT01",
                "price": 850.00,
                "image_url": None,
                "is_custom": False
            },
            {
                "id": "M10",
                "sales_part_no": "SWITCH-MCB-32A",
                "description": "32A MCB Circuit Breaker",
                "site": "3DT01",
                "price": 45.00,
                "image_url": None,
                "is_custom": False
            },
            {
                "id": "CUSTOM-001",
                "sales_part_no": "CUSTOM",
                "description": "Custom Task - Electrical Installation",
                "site": "3DT01",
                "price": 0.00,
                "image_url": None,
                "is_custom": True
            },
            {
                "id": "CUSTOM-002",
                "sales_part_no": "CUSTOM",
                "description": "Custom Task - Cable Laying",
                "site": "3DT01",
                "price": 0.00,
                "image_url": None,
                "is_custom": True
            }
        ]
        
        for material_data in materials_data:
            material = Material(**material_data)
            db.add(material)
        
        db.commit()
        print("✓ Materials created")
        
        # Create equipment
        equipment_data = [
            {
                "id": "E01",
                "name": "Crane 50T",
                "category": "Heavy Equipment",
                "site": "3DT01",
                "price": 5000.00,
                "image_url": None
            },
            {
                "id": "E02",
                "name": "Excavator",
                "category": "Heavy Equipment",
                "site": "3DT01",
                "price": 3000.00,
                "image_url": None
            },
            {
                "id": "E03",
                "name": "Generator Set",
                "category": "Power Equipment",
                "site": "3DT01",
                "price": 2000.00,
                "image_url": None
            },
            {
                "id": "E04",
                "name": "Welding Machine",
                "category": "Tools",
                "site": "3DT01",
                "price": 800.00,
                "image_url": None
            },
            {
                "id": "E05",
                "name": "Compressor",
                "category": "Tools",
                "site": "3DT01",
                "price": 1200.00,
                "image_url": None
            },
            {
                "id": "E06",
                "name": "Drill Rig",
                "category": "Heavy Equipment",
                "site": "3DT01",
                "price": 4000.00,
                "image_url": None
            },
            {
                "id": "E07",
                "name": "Concrete Mixer",
                "category": "Construction Equipment",
                "site": "3DT01",
                "price": 1500.00,
                "image_url": None
            },
            {
                "id": "E08",
                "name": "Forklift",
                "category": "Material Handling",
                "site": "3DT01",
                "price": 2500.00,
                "image_url": None
            }
        ]
        
        for equipment_data in equipment_data:
            equipment = Equipment(**equipment_data)
            db.add(equipment)
        
        db.commit()
        print("✓ Equipment created")
        
        # Create labour roles
        labour_roles_data = [
            # NSW Labour Rates
            {
                "id": "LR001",
                "labour_type": "Labour Normal",
                "hours": 8,
                "cost_per_person": 75.00,
                "state_code": StateCode.NSW,
                "state_adjustment": 1.0
            },
            {
                "id": "LR002",
                "labour_type": "OT",
                "hours": 2,
                "cost_per_person": 110.00,
                "state_code": StateCode.NSW,
                "state_adjustment": 1.0
            },
            {
                "id": "LR003",
                "labour_type": "Site visit",
                "hours": 3,
                "cost_per_person": 65.00,
                "state_code": StateCode.NSW,
                "state_adjustment": 1.0
            },
            {
                "id": "LR004",
                "labour_type": "Mobilisation",
                "hours": 2,
                "cost_per_person": 80.00,
                "state_code": StateCode.NSW,
                "state_adjustment": 1.0
            },
            {
                "id": "LR005",
                "labour_type": "Stand down",
                "hours": 4,
                "cost_per_person": 50.00,
                "state_code": StateCode.NSW,
                "state_adjustment": 1.0
            },
            {
                "id": "LR006",
                "labour_type": "Inductions",
                "hours": 1,
                "cost_per_person": 45.00,
                "state_code": StateCode.NSW,
                "state_adjustment": 1.0
            },
            {
                "id": "LR007",
                "labour_type": "Test/Commission",
                "hours": 6,
                "cost_per_person": 95.00,
                "state_code": StateCode.NSW,
                "state_adjustment": 1.0
            },
            {
                "id": "LR008",
                "labour_type": "Documentation",
                "hours": 5,
                "cost_per_person": 70.00,
                "state_code": StateCode.NSW,
                "state_adjustment": 1.0
            },
            # VIC Labour Rates
            {
                "id": "LR009",
                "labour_type": "Labour Normal",
                "hours": 8,
                "cost_per_person": 75.00,
                "state_code": StateCode.VIC,
                "state_adjustment": 1.0
            },
            {
                "id": "LR010",
                "labour_type": "OT",
                "hours": 2,
                "cost_per_person": 110.00,
                "state_code": StateCode.VIC,
                "state_adjustment": 1.0
            },
            {
                "id": "LR011",
                "labour_type": "Site visit",
                "hours": 3,
                "cost_per_person": 65.00,
                "state_code": StateCode.VIC,
                "state_adjustment": 1.0
            },
            {
                "id": "LR012",
                "labour_type": "Mobilisation",
                "hours": 2,
                "cost_per_person": 80.00,
                "state_code": StateCode.VIC,
                "state_adjustment": 1.0
            },
            {
                "id": "LR013",
                "labour_type": "Stand down",
                "hours": 4,
                "cost_per_person": 50.00,
                "state_code": StateCode.VIC,
                "state_adjustment": 1.0
            },
            {
                "id": "LR014",
                "labour_type": "Inductions",
                "hours": 1,
                "cost_per_person": 45.00,
                "state_code": StateCode.VIC,
                "state_adjustment": 1.0
            },
            {
                "id": "LR015",
                "labour_type": "Test/Commission",
                "hours": 6,
                "cost_per_person": 95.00,
                "state_code": StateCode.VIC,
                "state_adjustment": 1.0
            },
            {
                "id": "LR016",
                "labour_type": "Documentation",
                "hours": 5,
                "cost_per_person": 70.00,
                "state_code": StateCode.VIC,
                "state_adjustment": 1.0
            },
            # QLD Labour Rates
            {
                "id": "LR017",
                "labour_type": "Labour Normal",
                "hours": 8,
                "cost_per_person": 75.00,
                "state_code": StateCode.QLD,
                "state_adjustment": 1.0
            },
            {
                "id": "LR018",
                "labour_type": "OT",
                "hours": 2,
                "cost_per_person": 110.00,
                "state_code": StateCode.QLD,
                "state_adjustment": 1.0
            },
            {
                "id": "LR019",
                "labour_type": "Site visit",
                "hours": 3,
                "cost_per_person": 65.00,
                "state_code": StateCode.QLD,
                "state_adjustment": 1.0
            },
            {
                "id": "LR020",
                "labour_type": "Mobilisation",
                "hours": 2,
                "cost_per_person": 80.00,
                "state_code": StateCode.QLD,
                "state_adjustment": 1.0
            },
            {
                "id": "LR021",
                "labour_type": "Stand down",
                "hours": 4,
                "cost_per_person": 50.00,
                "state_code": StateCode.QLD,
                "state_adjustment": 1.0
            },
            {
                "id": "LR022",
                "labour_type": "Inductions",
                "hours": 1,
                "cost_per_person": 45.00,
                "state_code": StateCode.QLD,
                "state_adjustment": 1.0
            },
            {
                "id": "LR023",
                "labour_type": "Test/Commission",
                "hours": 6,
                "cost_per_person": 95.00,
                "state_code": StateCode.QLD,
                "state_adjustment": 1.0
            },
            {
                "id": "LR024",
                "labour_type": "Documentation",
                "hours": 5,
                "cost_per_person": 70.00,
                "state_code": StateCode.QLD,
                "state_adjustment": 1.0
            },
            # NT Labour Rates (OT is 10% cheaper)
            {
                "id": "LR025",
                "labour_type": "Labour Normal",
                "hours": 8,
                "cost_per_person": 75.00,
                "state_code": StateCode.NT,
                "state_adjustment": 1.0
            },
            {
                "id": "LR026",
                "labour_type": "OT",
                "hours": 2,
                "cost_per_person": 100.00,  # 10% cheaper than other states
                "state_code": StateCode.NT,
                "state_adjustment": 1.0
            },
            {
                "id": "LR027",
                "labour_type": "Site visit",
                "hours": 3,
                "cost_per_person": 65.00,
                "state_code": StateCode.NT,
                "state_adjustment": 1.0
            },
            {
                "id": "LR028",
                "labour_type": "Mobilisation",
                "hours": 2,
                "cost_per_person": 80.00,
                "state_code": StateCode.NT,
                "state_adjustment": 1.0
            },
            {
                "id": "LR029",
                "labour_type": "Stand down",
                "hours": 4,
                "cost_per_person": 50.00,
                "state_code": StateCode.NT,
                "state_adjustment": 1.0
            },
            {
                "id": "LR030",
                "labour_type": "Inductions",
                "hours": 1,
                "cost_per_person": 45.00,
                "state_code": StateCode.NT,
                "state_adjustment": 1.0
            },
            {
                "id": "LR031",
                "labour_type": "Test/Commission",
                "hours": 6,
                "cost_per_person": 95.00,
                "state_code": StateCode.NT,
                "state_adjustment": 1.0
            },
            {
                "id": "LR032",
                "labour_type": "Documentation",
                "hours": 5,
                "cost_per_person": 70.00,
                "state_code": StateCode.NT,
                "state_adjustment": 1.0
            }
        ]
        
        for labour_role_data in labour_roles_data:
            labour_role = LabourRole(**labour_role_data)
            db.add(labour_role)
        
        db.commit()
        print("✓ Labour roles created")
        
        # Create system configurations
        system_configs_data = [
            {
                "key": "default_risk_rate",
                "value": "10",
                "description": "Default risk rate percentage for projects"
            },
            {
                "key": "crane_fee_enabled",
                "value": "true",
                "description": "Whether crane fee option is enabled by default"
            },
            {
                "key": "max_project_budget",
                "value": "1000000",
                "description": "Maximum allowed project budget"
            },
            {
                "key": "notification_retention_days",
                "value": "30",
                "description": "Number of days to retain notifications"
            },
            {
                "key": "audit_log_retention_days",
                "value": "365",
                "description": "Number of days to retain audit logs"
            }
        ]
        
        for config_data in system_configs_data:
            config = SystemConfig(**config_data)
            db.add(config)
        
        db.commit()
        print("✓ System configurations created")
        
        print("✅ Database seeding completed successfully!")
        
    except Exception as e:
        print(f"❌ Error seeding database: {e}")
        db.rollback()
        raise
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()