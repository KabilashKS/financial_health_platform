from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, JSON, Text, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class Business(Base):
    __tablename__ = "businesses"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    industry = Column(String(100), nullable=False)
    business_type = Column(String(100))
    registration_number = Column(String(100), unique=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    financial_data = relationship("FinancialData", back_populates="business")
    analyses = relationship("Analysis", back_populates="business")

class FinancialData(Base):
    __tablename__ = "financial_data"
    
    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id"))
    period_start = Column(DateTime)
    period_end = Column(DateTime)
    data_type = Column(String(50))  # balance_sheet, income_statement, cash_flow
    
    # Encrypted financial data
    encrypted_data = Column(Text, nullable=False)
    data_hash = Column(String(255))
    
    # Metadata
    source = Column(String(50))  # upload, api, manual
    file_name = Column(String(255))
    uploaded_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    business = relationship("Business", back_populates="financial_data")

class Analysis(Base):
    __tablename__ = "analyses"
    
    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id"))
    analysis_date = Column(DateTime, default=datetime.utcnow)
    
    # Financial metrics (encrypted)
    encrypted_metrics = Column(Text, nullable=False)
    
    # Risk assessment
    risk_score = Column(Float)
    risk_level = Column(String(20))  # low, medium, high
    risk_factors = Column(JSON)
    
    # Credit assessment
    credit_score = Column(Float)
    credit_rating = Column(String(20))
    
    # Recommendations
    recommendations = Column(JSON)
    optimization_strategies = Column(JSON)
    
    # Forecast
    forecast_data = Column(JSON)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    business = relationship("Business", back_populates="analyses")

class Report(Base):
    __tablename__ = "reports"
    
    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id"))
    report_type = Column(String(50))  # financial_health, investor, compliance
    language = Column(String(10), default="en")
    report_data = Column(JSON)
    generated_at = Column(DateTime, default=datetime.utcnow)
    download_url = Column(String(500))

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True)
    username = Column(String(100), unique=True)
    hashed_password = Column(String(255))
    business_id = Column(Integer, ForeignKey("businesses.id"))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)