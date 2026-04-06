from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import Optional
from datetime import datetime
from app.database import get_db
from app.models.record import FinancialRecord
from app.dependencies import get_current_user, require_analyst
from app.models.user import User

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

# Summary - Analyst and Admin
@router.get("/summary")
def get_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_analyst)
):
    if current_user.role != "admin":
        base_filter = [
            FinancialRecord.is_deleted == 0,
            FinancialRecord.created_by == current_user.id
        ]
    else:
        base_filter = [FinancialRecord.is_deleted == 0]
    total_income = db.query(func.sum(FinancialRecord.amount)).filter(
        *base_filter,
        FinancialRecord.type == "income"
    ).scalar() or 0

    total_expense = db.query(func.sum(FinancialRecord.amount)).filter(
        *base_filter,
        FinancialRecord.type == "expense",
    ).scalar() or 0

    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "net_balance": total_income - total_expense
    }

# Category wise totals - Analyst and Admin
@router.get("/categories")
def get_category_totals(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_analyst)
):
    if current_user.role != "admin":
        base_filter = [
            FinancialRecord.is_deleted == 0,
            FinancialRecord.created_by == current_user.id
        ]
    else:
        base_filter = [FinancialRecord.is_deleted == 0]
    results = db.query(
        FinancialRecord.category,
        FinancialRecord.type,
        func.sum(FinancialRecord.amount).label("total")
    ).filter(
        *base_filter
    ).group_by(
        FinancialRecord.category,
        FinancialRecord.type
    ).all()

    return [
        {
            "category": r.category,
            "type": r.type,
            "total": r.total
        }
        for r in results
    ]

# Recent activity - All logged in users
@router.get("/recent")
def get_recent_activity(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    limit: int = Query(5, description="Number of recent records")
):
    records = db.query(FinancialRecord).filter(
        FinancialRecord.is_deleted == 0
    )
    if current_user.role != "admin":
        records = records.filter(FinancialRecord.created_by == current_user.id)
    records = records.order_by(
        FinancialRecord.created_at.desc()
    ).limit(limit).all()

    return records

# Monthly trends - Analyst and Admin
@router.get("/trends")
def get_monthly_trends(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_analyst)
):
    if current_user.role != "admin":
        base_filter = [
            FinancialRecord.is_deleted == 0,
            FinancialRecord.created_by == current_user.id
        ]
    else:
        base_filter = [FinancialRecord.is_deleted == 0]

    results = db.query(
        func.strftime("%Y-%m", FinancialRecord.date).label("month"),
        FinancialRecord.type,
        func.sum(FinancialRecord.amount).label("total")
    ).filter(
        *base_filter
    ).group_by(
        func.strftime("%Y-%m", FinancialRecord.date),
        FinancialRecord.type
    ).order_by(
        func.strftime("%Y-%m", FinancialRecord.date)
    ).all()

    return [
        {
            "month": r.month,
            "type": r.type,
            "total": r.total
        }
        for r in results
    ]
