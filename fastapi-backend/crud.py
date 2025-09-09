from sqlalchemy.orm import Session, joinedload
from sqlalchemy import and_, or_, func, desc, asc
from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
import uuid

from .models import (
    User, Project, Material, Equipment, LabourRole, 
    ProjectMaterial, ProjectEquipment, ProjectLabor, ProjectTask, ProjectExternalCost,
    Notification, PriceChangeLog, SystemConfig, AuditLog,
    UserRole, ProjectStatus, ProjectPriority, NotificationType, NotificationSeverity,
    StateCode, TaskStatus
)
from .schemas import (
    UserCreate, UserUpdate, ProjectCreate, ProjectUpdate, MaterialCreate, MaterialUpdate,
    EquipmentCreate, EquipmentUpdate, LabourRoleCreate, LabourRoleUpdate,
    ProjectMaterialCreate, ProjectEquipmentCreate, ProjectLaborCreate,
    ProjectTaskCreate, ProjectTaskUpdate, ProjectExternalCostCreate,
    NotificationCreate, PriceChangeLogCreate, SystemConfigCreate, SystemConfigUpdate,
    SearchFilters, PaginationParams
)

# User CRUD
class UserCRUD:
    @staticmethod
    def get_user(db: Session, user_id: str) -> Optional[User]:
        return db.query(User).filter(User.id == user_id).first()
    
    @staticmethod
    def get_user_by_email(db: Session, email: str) -> Optional[User]:
        return db.query(User).filter(User.email == email).first()
    
    @staticmethod
    def get_user_by_username(db: Session, username: str) -> Optional[User]:
        return db.query(User).filter(User.username == username).first()
    
    @staticmethod
    def get_users(db: Session, skip: int = 0, limit: int = 100) -> List[User]:
        return db.query(User).offset(skip).limit(limit).all()
    
    @staticmethod
    def create_user(db: Session, user: UserCreate, hashed_password: str) -> User:
        db_user = User(
            username=user.username,
            email=user.email,
            password_hash=hashed_password,
            role=user.role
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    
    @staticmethod
    def update_user(db: Session, user_id: str, user_update: UserUpdate) -> Optional[User]:
        db_user = db.query(User).filter(User.id == user_id).first()
        if db_user:
            update_data = user_update.dict(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_user, field, value)
            db.commit()
            db.refresh(db_user)
        return db_user
    
    @staticmethod
    def delete_user(db: Session, user_id: str) -> bool:
        db_user = db.query(User).filter(User.id == user_id).first()
        if db_user:
            db.delete(db_user)
            db.commit()
            return True
        return False

# Project CRUD
class ProjectCRUD:
    @staticmethod
    def get_project(db: Session, project_id: str) -> Optional[Project]:
        return db.query(Project).options(
            joinedload(Project.manager_user),
            joinedload(Project.project_materials).joinedload(ProjectMaterial.material),
            joinedload(Project.project_equipment).joinedload(ProjectEquipment.equipment),
            joinedload(Project.project_labor).joinedload(ProjectLabor.labour_role),
            joinedload(Project.project_tasks),
            joinedload(Project.project_external_costs)
        ).filter(Project.id == project_id).first()
    
    @staticmethod
    def get_projects(db: Session, skip: int = 0, limit: int = 100, filters: Optional[SearchFilters] = None) -> List[Project]:
        query = db.query(Project).options(joinedload(Project.manager_user))
        
        if filters:
            if filters.search_term:
                query = query.filter(
                    or_(
                        Project.name.ilike(f"%{filters.search_term}%"),
                        Project.description.ilike(f"%{filters.search_term}%")
                    )
                )
            if filters.status:
                query = query.filter(Project.status == filters.status)
            if filters.priority:
                query = query.filter(Project.priority == filters.priority)
            if filters.manager_id:
                query = query.filter(Project.manager_id == filters.manager_id)
            if filters.category:
                query = query.filter(Project.category == filters.category)
            if filters.start_date_from:
                query = query.filter(Project.start_date >= filters.start_date_from)
            if filters.start_date_to:
                query = query.filter(Project.start_date <= filters.start_date_to)
            if filters.budget_min:
                query = query.filter(Project.budget >= filters.budget_min)
            if filters.budget_max:
                query = query.filter(Project.budget <= filters.budget_max)
        
        return query.offset(skip).limit(limit).all()
    
    @staticmethod
    def get_recent_projects(db: Session, limit: int = 5) -> List[Project]:
        return db.query(Project).options(joinedload(Project.manager_user)).order_by(
            desc(Project.created_at)
        ).limit(limit).all()
    
    @staticmethod
    def create_project(db: Session, project: ProjectCreate) -> Project:
        db_project = Project(**project.dict())
        db.add(db_project)
        db.commit()
        db.refresh(db_project)
        return db_project
    
    @staticmethod
    def update_project(db: Session, project_id: str, project_update: ProjectUpdate) -> Optional[Project]:
        db_project = db.query(Project).filter(Project.id == project_id).first()
        if db_project:
            update_data = project_update.dict(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_project, field, value)
            db.commit()
            db.refresh(db_project)
        return db_project
    
    @staticmethod
    def delete_project(db: Session, project_id: str) -> bool:
        db_project = db.query(Project).filter(Project.id == project_id).first()
        if db_project:
            db.delete(db_project)
            db.commit()
            return True
        return False
    
    @staticmethod
    def calculate_project_totals(db: Session, project_id: str) -> Dict[str, float]:
        project = db.query(Project).filter(Project.id == project_id).first()
        if not project:
            return {}
        
        # Calculate totals from related entities
        materials_total = db.query(func.sum(ProjectMaterial.total_price)).filter(
            ProjectMaterial.project_id == project_id
        ).scalar() or 0.0
        
        equipment_total = db.query(func.sum(ProjectEquipment.total_price)).filter(
            ProjectEquipment.project_id == project_id
        ).scalar() or 0.0
        
        labor_total = db.query(func.sum(ProjectLabor.total_cost)).filter(
            ProjectLabor.project_id == project_id
        ).scalar() or 0.0
        
        external_total = db.query(func.sum(ProjectExternalCost.amount)).filter(
            and_(
                ProjectExternalCost.project_id == project_id,
                ProjectExternalCost.is_enabled == True
            )
        ).scalar() or 0.0
        
        grand_total = materials_total + equipment_total + labor_total + external_total
        
        return {
            "materials_total": materials_total,
            "equipment_total": equipment_total,
            "labor_total": labor_total,
            "external_total": external_total,
            "grand_total": grand_total
        }

# Material CRUD
class MaterialCRUD:
    @staticmethod
    def get_material(db: Session, material_id: str) -> Optional[Material]:
        return db.query(Material).filter(Material.id == material_id).first()
    
    @staticmethod
    def get_materials(db: Session, skip: int = 0, limit: int = 100, search: Optional[str] = None) -> List[Material]:
        query = db.query(Material).filter(Material.is_active == True)
        
        if search:
            query = query.filter(
                or_(
                    Material.id.ilike(f"%{search}%"),
                    Material.sales_part_no.ilike(f"%{search}%"),
                    Material.description.ilike(f"%{search}%")
                )
            )
        
        return query.offset(skip).limit(limit).all()
    
    @staticmethod
    def create_material(db: Session, material: MaterialCreate) -> Material:
        db_material = Material(**material.dict())
        db.add(db_material)
        db.commit()
        db.refresh(db_material)
        return db_material
    
    @staticmethod
    def update_material(db: Session, material_id: str, material_update: MaterialUpdate) -> Optional[Material]:
        db_material = db.query(Material).filter(Material.id == material_id).first()
        if db_material:
            # Track price change if price is being updated
            if material_update.price and material_update.price != db_material.price:
                price_change = PriceChangeLog(
                    entity_type="material",
                    entity_id=material_id,
                    entity_name=db_material.description,
                    old_price=db_material.price,
                    new_price=material_update.price
                )
                db.add(price_change)
            
            update_data = material_update.dict(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_material, field, value)
            db.commit()
            db.refresh(db_material)
        return db_material
    
    @staticmethod
    def delete_material(db: Session, material_id: str) -> bool:
        db_material = db.query(Material).filter(Material.id == material_id).first()
        if db_material:
            db_material.is_active = False
            db.commit()
            return True
        return False

# Equipment CRUD
class EquipmentCRUD:
    @staticmethod
    def get_equipment(db: Session, equipment_id: str) -> Optional[Equipment]:
        return db.query(Equipment).filter(Equipment.id == equipment_id).first()
    
    @staticmethod
    def get_equipment_list(db: Session, skip: int = 0, limit: int = 100, search: Optional[str] = None) -> List[Equipment]:
        query = db.query(Equipment).filter(Equipment.is_active == True)
        
        if search:
            query = query.filter(
                or_(
                    Equipment.id.ilike(f"%{search}%"),
                    Equipment.name.ilike(f"%{search}%"),
                    Equipment.category.ilike(f"%{search}%")
                )
            )
        
        return query.offset(skip).limit(limit).all()
    
    @staticmethod
    def create_equipment(db: Session, equipment: EquipmentCreate) -> Equipment:
        db_equipment = Equipment(**equipment.dict())
        db.add(db_equipment)
        db.commit()
        db.refresh(db_equipment)
        return db_equipment
    
    @staticmethod
    def update_equipment(db: Session, equipment_id: str, equipment_update: EquipmentUpdate) -> Optional[Equipment]:
        db_equipment = db.query(Equipment).filter(Equipment.id == equipment_id).first()
        if db_equipment:
            # Track price change if price is being updated
            if equipment_update.price and equipment_update.price != db_equipment.price:
                price_change = PriceChangeLog(
                    entity_type="equipment",
                    entity_id=equipment_id,
                    entity_name=db_equipment.name,
                    old_price=db_equipment.price,
                    new_price=equipment_update.price
                )
                db.add(price_change)
            
            update_data = equipment_update.dict(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_equipment, field, value)
            db.commit()
            db.refresh(db_equipment)
        return db_equipment
    
    @staticmethod
    def delete_equipment(db: Session, equipment_id: str) -> bool:
        db_equipment = db.query(Equipment).filter(Equipment.id == equipment_id).first()
        if db_equipment:
            db_equipment.is_active = False
            db.commit()
            return True
        return False

# Labour Role CRUD
class LabourRoleCRUD:
    @staticmethod
    def get_labour_role(db: Session, role_id: str) -> Optional[LabourRole]:
        return db.query(LabourRole).filter(LabourRole.id == role_id).first()
    
    @staticmethod
    def get_labour_roles(db: Session, skip: int = 0, limit: int = 100, state_code: Optional[StateCode] = None) -> List[LabourRole]:
        query = db.query(LabourRole).filter(LabourRole.is_active == True)
        
        if state_code:
            query = query.filter(LabourRole.state_code == state_code)
        
        return query.offset(skip).limit(limit).all()
    
    @staticmethod
    def create_labour_role(db: Session, labour_role: LabourRoleCreate) -> LabourRole:
        db_labour_role = LabourRole(**labour_role.dict())
        db.add(db_labour_role)
        db.commit()
        db.refresh(db_labour_role)
        return db_labour_role
    
    @staticmethod
    def update_labour_role(db: Session, role_id: str, labour_role_update: LabourRoleUpdate) -> Optional[LabourRole]:
        db_labour_role = db.query(LabourRole).filter(LabourRole.id == role_id).first()
        if db_labour_role:
            # Track price change if cost_per_person is being updated
            if labour_role_update.cost_per_person and labour_role_update.cost_per_person != db_labour_role.cost_per_person:
                price_change = PriceChangeLog(
                    entity_type="labor",
                    entity_id=role_id,
                    entity_name=f"{db_labour_role.labour_type} ({db_labour_role.state_code})",
                    old_price=db_labour_role.cost_per_person,
                    new_price=labour_role_update.cost_per_person
                )
                db.add(price_change)
            
            update_data = labour_role_update.dict(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_labour_role, field, value)
            db.commit()
            db.refresh(db_labour_role)
        return db_labour_role
    
    @staticmethod
    def delete_labour_role(db: Session, role_id: str) -> bool:
        db_labour_role = db.query(LabourRole).filter(LabourRole.id == role_id).first()
        if db_labour_role:
            db_labour_role.is_active = False
            db.commit()
            return True
        return False
    
    @staticmethod
    def get_effective_rate(db: Session, labour_type: str, state_code: StateCode) -> float:
        labour_role = db.query(LabourRole).filter(
            and_(
                LabourRole.labour_type == labour_type,
                LabourRole.state_code == state_code,
                LabourRole.is_active == True
            )
        ).first()
        
        if labour_role:
            return labour_role.cost_per_person * labour_role.state_adjustment
        return 0.0

# Project Component CRUD
class ProjectMaterialCRUD:
    @staticmethod
    def add_material_to_project(db: Session, project_material: ProjectMaterialCreate) -> ProjectMaterial:
        db_project_material = ProjectMaterial(**project_material.dict())
        db.add(db_project_material)
        db.commit()
        db.refresh(db_project_material)
        return db_project_material
    
    @staticmethod
    def remove_material_from_project(db: Session, project_id: str, material_id: str) -> bool:
        db_project_material = db.query(ProjectMaterial).filter(
            and_(
                ProjectMaterial.project_id == project_id,
                ProjectMaterial.material_id == material_id
            )
        ).first()
        
        if db_project_material:
            db.delete(db_project_material)
            db.commit()
            return True
        return False

class ProjectEquipmentCRUD:
    @staticmethod
    def add_equipment_to_project(db: Session, project_equipment: ProjectEquipmentCreate) -> ProjectEquipment:
        db_project_equipment = ProjectEquipment(**project_equipment.dict())
        db.add(db_project_equipment)
        db.commit()
        db.refresh(db_project_equipment)
        return db_project_equipment
    
    @staticmethod
    def remove_equipment_from_project(db: Session, project_id: str, equipment_id: str) -> bool:
        db_project_equipment = db.query(ProjectEquipment).filter(
            and_(
                ProjectEquipment.project_id == project_id,
                ProjectEquipment.equipment_id == equipment_id
            )
        ).first()
        
        if db_project_equipment:
            db.delete(db_project_equipment)
            db.commit()
            return True
        return False

class ProjectLaborCRUD:
    @staticmethod
    def add_labor_to_project(db: Session, project_labor: ProjectLaborCreate) -> ProjectLabor:
        db_project_labor = ProjectLabor(**project_labor.dict())
        db.add(db_project_labor)
        db.commit()
        db.refresh(db_project_labor)
        return db_project_labor
    
    @staticmethod
    def remove_labor_from_project(db: Session, project_id: str, labor_id: str) -> bool:
        db_project_labor = db.query(ProjectLabor).filter(
            and_(
                ProjectLabor.project_id == project_id,
                ProjectLabor.id == labor_id
            )
        ).first()
        
        if db_project_labor:
            db.delete(db_project_labor)
            db.commit()
            return True
        return False

# Notification CRUD
class NotificationCRUD:
    @staticmethod
    def get_notifications(db: Session, user_id: str, skip: int = 0, limit: int = 50) -> List[Notification]:
        return db.query(Notification).filter(
            Notification.user_id == user_id
        ).order_by(desc(Notification.created_at)).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_unread_notifications(db: Session, user_id: str) -> List[Notification]:
        return db.query(Notification).filter(
            and_(
                Notification.user_id == user_id,
                Notification.is_read == False
            )
        ).order_by(desc(Notification.created_at)).all()
    
    @staticmethod
    def create_notification(db: Session, notification: NotificationCreate) -> Notification:
        db_notification = Notification(**notification.dict())
        db.add(db_notification)
        db.commit()
        db.refresh(db_notification)
        return db_notification
    
    @staticmethod
    def mark_notification_read(db: Session, notification_id: str) -> bool:
        db_notification = db.query(Notification).filter(Notification.id == notification_id).first()
        if db_notification:
            db_notification.is_read = True
            db.commit()
            return True
        return False
    
    @staticmethod
    def mark_all_notifications_read(db: Session, user_id: str) -> int:
        updated = db.query(Notification).filter(
            and_(
                Notification.user_id == user_id,
                Notification.is_read == False
            )
        ).update({"is_read": True})
        db.commit()
        return updated

# System Config CRUD
class SystemConfigCRUD:
    @staticmethod
    def get_config(db: Session, key: str) -> Optional[SystemConfig]:
        return db.query(SystemConfig).filter(
            and_(
                SystemConfig.key == key,
                SystemConfig.is_active == True
            )
        ).first()
    
    @staticmethod
    def get_configs(db: Session) -> List[SystemConfig]:
        return db.query(SystemConfig).filter(SystemConfig.is_active == True).all()
    
    @staticmethod
    def create_config(db: Session, config: SystemConfigCreate) -> SystemConfig:
        db_config = SystemConfig(**config.dict())
        db.add(db_config)
        db.commit()
        db.refresh(db_config)
        return db_config
    
    @staticmethod
    def update_config(db: Session, key: str, config_update: SystemConfigUpdate) -> Optional[SystemConfig]:
        db_config = db.query(SystemConfig).filter(SystemConfig.key == key).first()
        if db_config:
            update_data = config_update.dict(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_config, field, value)
            db.commit()
            db.refresh(db_config)
        return db_config

# Audit Log CRUD
class AuditLogCRUD:
    @staticmethod
    def create_audit_log(db: Session, audit_log: AuditLogCreate) -> AuditLog:
        db_audit_log = AuditLog(**audit_log.dict())
        db.add(db_audit_log)
        db.commit()
        db.refresh(db_audit_log)
        return db_audit_log
    
    @staticmethod
    def get_audit_logs(db: Session, skip: int = 0, limit: int = 100, user_id: Optional[str] = None) -> List[AuditLog]:
        query = db.query(AuditLog)
        
        if user_id:
            query = query.filter(AuditLog.user_id == user_id)
        
        return query.order_by(desc(AuditLog.created_at)).offset(skip).limit(limit).all()

# Dashboard CRUD
class DashboardCRUD:
    @staticmethod
    def get_dashboard_stats(db: Session) -> Dict[str, Any]:
        total_projects = db.query(Project).count()
        active_projects = db.query(Project).filter(Project.status == ProjectStatus.IN_PROGRESS).count()
        completed_projects = db.query(Project).filter(Project.status == ProjectStatus.COMPLETED).count()
        
        total_budget = db.query(func.sum(Project.budget)).scalar() or 0.0
        total_spent = db.query(func.sum(Project.actual_cost)).scalar() or 0.0
        
        total_materials = db.query(Material).filter(Material.is_active == True).count()
        total_equipment = db.query(Equipment).filter(Equipment.is_active == True).count()
        total_labor_roles = db.query(LabourRole).filter(LabourRole.is_active == True).count()
        
        unread_notifications = db.query(Notification).filter(Notification.is_read == False).count()
        
        return {
            "total_projects": total_projects,
            "active_projects": active_projects,
            "completed_projects": completed_projects,
            "total_budget": total_budget,
            "total_spent": total_spent,
            "total_materials": total_materials,
            "total_equipment": total_equipment,
            "total_labor_roles": total_labor_roles,
            "unread_notifications": unread_notifications
        }