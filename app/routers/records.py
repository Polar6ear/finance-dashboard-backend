from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from app.database import get_db
from app.models.record import FinancialRecord
from app.schemas.record import RecordCreate, RecordListResponse, RecordUpdate, RecordResponse
from app.dependencies import get_current_user, require_admin
from app.models.user import User
from sqlalchemy import or_

router = APIRouter(prefix="/records", tags=["Financial Records"])

# Create record - Admin only
@router.post("/", response_model=RecordResponse, status_code=201)
def create_record(
    record_data: RecordCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    new_record = FinancialRecord(
        amount=record_data.amount,
        type=record_data.type,
        category=record_data.category,
        date=record_data.date,
        notes=record_data.notes,
        created_by=current_user.id
    )
    db.add(new_record)
    db.commit()
    db.refresh(new_record)
    return new_record

# Get all records - All logged in users
@router.get("/", response_model=RecordListResponse)
def get_records(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    type: Optional[str] = Query(None, description="Filter by income or expense"),
    category: Optional[str] = Query(None, description="Filter by category"),
    start_date: Optional[datetime] = Query(None, description="Filter from date"),
    end_date: Optional[datetime] = Query(None, description="Filter to date"),
    search: Optional[str] = Query(None, description="Search in category or notes"),
    skip: int = Query(0, description="Pagination skip"),
    limit: int = Query(10, description="Pagination limit")
):
    query = db.query(FinancialRecord).filter(FinancialRecord.is_deleted == 0)

    if current_user.role != "admin":
        query = query.filter(FinancialRecord.created_by == current_user.id)
    if type:
        query = query.filter(FinancialRecord.type == type)
    if category:
        query = query.filter(FinancialRecord.category == category)
    if start_date:
        query = query.filter(FinancialRecord.date >= start_date)
    if end_date:
        query = query.filter(FinancialRecord.date <= end_date)
    if search:
        query = query.filter(
            or_(
                FinancialRecord.category.ilike(f"%{search}%"),
                FinancialRecord.notes.ilike(f"%{search}%")
            )
        )
    
    total = query.count()
    records = query.offset(skip).limit(limit).all()
    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "data": records
    }

# Get single record - All logged in users
@router.get("/{record_id}", response_model=RecordResponse)
def get_record(
    record_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = db.query(FinancialRecord).filter(
        FinancialRecord.id == record_id,
        FinancialRecord.is_deleted == 0
    )
    if current_user.role != "admin":
        query = query.filter(FinancialRecord.created_by == current_user.id)

    record = query.first()
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Record not found"
        )
    return record

# Update record - Admin only
@router.put("/{record_id}", response_model=RecordResponse)
def update_record(
    record_id: int,
    record_data: RecordUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    query = db.query(FinancialRecord).filter(
        FinancialRecord.id == record_id,
        FinancialRecord.is_deleted == 0
    )
    if current_user.role != "admin":
        query = query.filter(FinancialRecord.created_by == current_user.id)

    record = query.first()

    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Record not found"
        )

    if record_data.amount is not None:
        if record_data.amount <= 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Amount must be greater than 0"
            )
        record.amount = record_data.amount
    if record_data.type is not None:
        if record_data.type not in ["income", "expense"]:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Type must be income or expense"
            )
        record.type = record_data.type
    if record_data.category is not None:
        record.category = record_data.category
    if record_data.date is not None:
        record.date = record_data.date
    if record_data.notes is not None:
        record.notes = record_data.notes

    db.commit()
    db.refresh(record)
    return record

# Delete record - Admin only (soft delete)
@router.delete("/{record_id}")
def delete_record(
    record_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    query = db.query(FinancialRecord).filter(
        FinancialRecord.id == record_id,
        FinancialRecord.is_deleted == 0
    )
    if current_user.role != "admin":
        query = query.filter(FinancialRecord.created_by == current_user.id)

    record = query.first()
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Record not found"
        )

    record.is_deleted = 1
    db.commit()
    return {"message": "Record deleted successfully"}
