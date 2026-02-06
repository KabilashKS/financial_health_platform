from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List, Optional, Dict, Any
import json
from datetime import datetime
from .models import User, FinancialData, Analysis, IndustryBenchmark, FinancialProduct, Base
from api.middleware.security import encrypt_data, decrypt_data

# User CRUD operations
def create_user(db: Session, email: str, password_hash: str, business_name: str = None, 
                industry: str = "general", language: str = "en") -> User:
    user = User(
        email=email,
        hashed_password=password_hash,
        business_name=business_name,
        industry=industry,
        language=language
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_user(db: Session, user_id: int) -> Optional[User]:
    return db.query(User).filter(User.id == user_id).first()

def get_user_by_email(db: Session, email: str) -> Optional[User]:
    return db.query(User).filter(User.email == email).first()

def update_user(db: Session, user_id: int, **kwargs) -> Optional[User]:
    user = get_user(db, user_id)
    if user:
        for key, value in kwargs.items():
            setattr(user, key, value)
        db.commit()
        db.refresh(user)
    return user

# Financial Data CRUD operations
def create_financial_data(db: Session, user_id: int, data_type: str, period: str,
                         raw_data: Dict[str, Any], processed_data: Dict[str, Any],
                         source: str = "manual_upload") -> FinancialData:
    
    # Encrypt sensitive data before storing
    encrypted_processed_data = encrypt_data(processed_data)
    
    financial_data = FinancialData(
        user_id=user_id,
        data_type=data_type,
        period=period,
        data=raw_data,
        processed_data=encrypted_processed_data,
        source=source
    )
    db.add(financial_data)
    db.commit()
    db.refresh(financial_data)
    return financial_data

def get_financial_data(db: Session, data_id: int, user_id: int = None) -> Optional[FinancialData]:
    query = db.query(FinancialData).filter(FinancialData.id == data_id)
    if user_id:
        query = query.filter(FinancialData.user_id == user_id)
    financial_data = query.first()
    
    if financial_data and financial_data.processed_data:
        # Decrypt data before returning
        financial_data.processed_data = decrypt_data(financial_data.processed_data)
    
    return financial_data

def get_user_financial_data(db: Session, user_id: int, limit: int = 100) -> List[FinancialData]:
    financial_data_list = db.query(FinancialData)\
        .filter(FinancialData.user_id == user_id)\
        .order_by(desc(FinancialData.uploaded_at))\
        .limit(limit)\
        .all()
    
    # Decrypt all data
    for data in financial_data_list:
        if data.processed_data:
            data.processed_data = decrypt_data(data.processed_data)
    
    return financial_data_list

def delete_financial_data(db: Session, data_id: int, user_id: int) -> bool:
    financial_data = db.query(FinancialData)\
        .filter(FinancialData.id == data_id, FinancialData.user_id == user_id)\
        .first()
    
    if financial_data:
        db.delete(financial_data)
        db.commit()
        return True
    return False

# Analysis CRUD operations
def create_analysis(db: Session, user_id: int, financial_data_id: int, 
                   analysis_type: str, metrics: Dict[str, Any], 
                   insights: Dict[str, Any], health_score: float,
                   recommendations: Dict[str, Any] = None) -> Analysis:
    
    analysis = Analysis(
        user_id=user_id,
        financial_data_id=financial_data_id,
        analysis_type=analysis_type,
        metrics=metrics,
        insights=insights,
        recommendations=recommendations or {},
        health_score=health_score
    )
    db.add(analysis)
    db.commit()
    db.refresh(analysis)
    return analysis

def get_analysis(db: Session, analysis_id: int, user_id: int = None) -> Optional[Analysis]:
    query = db.query(Analysis).filter(Analysis.id == analysis_id)
    if user_id:
        query = query.filter(Analysis.user_id == user_id)
    return query.first()

def get_user_analyses(db: Session, user_id: int, limit: int = 50) -> List[Analysis]:
    return db.query(Analysis)\
        .filter(Analysis.user_id == user_id)\
        .order_by(desc(Analysis.created_at))\
        .limit(limit)\
        .all()

# Industry Benchmarks
def get_industry_benchmarks(db: Session, industry: str = None) -> List[IndustryBenchmark]:
    query = db.query(IndustryBenchmark)
    if industry:
        query = query.filter(IndustryBenchmark.industry == industry)
    return query.all()

def get_financial_products(db: Session, industry: str = None, 
                          min_score: float = None, max_amount: float = None) -> List[FinancialProduct]:
    query = db.query(FinancialProduct)
    
    if industry:
        query = query.filter(FinancialProduct.industry_specific.contains([industry]))
    
    # Note: In production, you'd have more sophisticated filtering
    # based on eligibility criteria stored in JSON field
    
    return query.order_by(FinancialProduct.interest_rate_min).all()

# Initialize sample data (for development)
def init_sample_data(db: Session):
    """Initialize database with sample data for development"""
    # Check if we already have data
    if db.query(IndustryBenchmark).count() == 0:
        # Add industry benchmarks
        benchmarks = [
            IndustryBenchmark(
                industry="manufacturing",
                metric_name="current_ratio",
                metric_value=1.8,
                percentile_25=1.2,
                percentile_50=1.8,
                percentile_75=2.4
            ),
            IndustryBenchmark(
                industry="manufacturing",
                metric_name="debt_to_equity",
                metric_value=1.2,
                percentile_25=0.6,
                percentile_50=1.2,
                percentile_75=1.8
            ),
            IndustryBenchmark(
                industry="retail",
                metric_name="current_ratio",
                metric_value=1.5,
                percentile_25=1.0,
                percentile_50=1.5,
                percentile_75=2.0
            ),
            IndustryBenchmark(
                industry="services",
                metric_name="current_ratio",
                metric_value=1.3,
                percentile_25=0.8,
                percentile_50=1.3,
                percentile_75=1.8
            ),
        ]
        
        for benchmark in benchmarks:
            db.add(benchmark)
        
        # Add sample financial products
        products = [
            FinancialProduct(
                provider="ABC Bank",
                product_type="business_loan",
                product_name="SME Growth Loan",
                interest_rate_min=8.5,
                interest_rate_max=10.5,
                tenure_min=12,
                tenure_max=60,
                amount_min=1000000,
                amount_max=20000000,
                eligibility_criteria={"min_turnover": 5000000, "min_business_age": 3},
                industry_specific=["manufacturing", "services", "retail"],
                features=["No collateral required", "Quick disbursal", "Flexible repayment"]
            ),
            FinancialProduct(
                provider="XYZ NBFC",
                product_type="working_capital",
                product_name="Quick Capital Line",
                interest_rate_min=12.0,
                interest_rate_max=15.0,
                tenure_min=3,
                tenure_max=24,
                amount_min=500000,
                amount_max=5000000,
                eligibility_criteria={"min_turnover": 1000000, "min_business_age": 1},
                industry_specific=["retail", "ecommerce", "services"],
                features=["Overdraft facility", "Interest only on utilized amount", "Renewable"]
            )
        ]
        
        for product in products:
            db.add(product)
        
        db.commit()
        print("Sample data initialized")