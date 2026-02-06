from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, JSON, Text, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import json
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Create engine
engine = create_engine(
    "postgresql://user:password@localhost/sme_finance",  # Update with your database URL
    echo=True  # Set to False in production
)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    business_name = Column(String)
    industry = Column(String)
    language = Column(String, default="en")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    financial_data = relationship("FinancialData", back_populates="user")
    analyses = relationship("Analysis", back_populates="user")

class FinancialData(Base):
    __tablename__ = "financial_data"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    data_type = Column(String)  # balance_sheet, income_statement, cash_flow, etc.
    period = Column(String)  # monthly, quarterly, yearly
    data = Column(JSON)  # Raw financial data
    processed_data = Column(JSON)  # Processed and normalized data
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())
    source = Column(String)  # manual_upload, api_integration
    
    # Relationships
    user = relationship("User", back_populates="financial_data")
    analyses = relationship("Analysis", back_populates="financial_data")

class Analysis(Base):
    __tablename__ = "analyses"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    financial_data_id = Column(Integer, ForeignKey("financial_data.id"))
    analysis_type = Column(String)  # health_check, risk_assessment, forecasting, etc.
    metrics = Column(JSON)  # Calculated metrics
    insights = Column(JSON)  # AI-generated insights
    recommendations = Column(JSON)  # Actionable recommendations
    health_score = Column(Float)  # Overall health score 0-100
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User", back_populates="analyses")
    financial_data = relationship("FinancialData", back_populates="analyses")

class IndustryBenchmark(Base):
    __tablename__ = "industry_benchmarks"
    
    id = Column(Integer, primary_key=True, index=True)
    industry = Column(String, index=True)
    metric_name = Column(String)
    metric_value = Column(Float)
    percentile_25 = Column(Float)
    percentile_50 = Column(Float)
    percentile_75 = Column(Float)
    updated_at = Column(DateTime(timezone=True), server_default=func.now())

class FinancialProduct(Base):
    __tablename__ = "financial_products"
    
    id = Column(Integer, primary_key=True, index=True)
    provider = Column(String)  # bank_name or nbfc_name
    product_type = Column(String)  # loan, credit_line, overdraft, etc.
    product_name = Column(String)
    interest_rate_min = Column(Float)
    interest_rate_max = Column(Float)
    tenure_min = Column(Integer)  # in months
    tenure_max = Column(Integer)
    amount_min = Column(Float)
    amount_max = Column(Float)
    eligibility_criteria = Column(JSON)
    industry_specific = Column(JSON)  # Industries this product targets
    features = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())