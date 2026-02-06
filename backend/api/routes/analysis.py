from fastapi import APIRouter, HTTPException, Depends, Query
from typing import Optional, List
import json

from core.analyzer.financial_analyzer import FinancialAnalyzer
from core.analyzer.risk_assessor import RiskAssessor
from core.analyzer.credit_scorer import CreditScorer
from services.ai_service import AIService
from services.forecasting import FinancialForecaster
from services.optimization import WorkingCapitalOptimizer
from database.crud import (
    get_financial_data,
    create_analysis,
    get_industry_benchmarks
)

router = APIRouter()

@router.post("/health-check")
async def perform_health_check(
    data_id: int,
    industry: str = "general",
    language: str = "en",
    user_id: int = Depends(lambda: 1)
):
    """Perform comprehensive financial health check"""
    
    try:
        # Fetch financial data
        financial_data = get_financial_data(data_id, user_id)
        if not financial_data:
            raise HTTPException(status_code=404, detail="Financial data not found")
        
        # Initialize analyzer
        analyzer = FinancialAnalyzer(financial_data.processed_data, industry)
        
        # Calculate metrics
        metrics = analyzer.calculate_all_metrics()
        
        # Calculate health score
        health_score = analyzer.generate_health_score()
        
        # Get industry benchmarks
        benchmarks = get_industry_benchmarks(industry)
        
        # Generate AI insights
        ai_service = AIService()
        insights = ai_service.generate_insights(metrics, industry, language)
        
        # Store analysis
        analysis = create_analysis(
            user_id=user_id,
            financial_data_id=data_id,
            analysis_type="health_check",
            metrics=metrics,
            insights=insights,
            health_score=health_score
        )
        
        return {
            "status": "success",
            "analysis_id": analysis.id,
            "health_score": health_score,
            "metrics": metrics,
            "insights": insights,
            "benchmarks": benchmarks
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error performing health check: {str(e)}")

@router.post("/risk-assessment")
async def assess_risks(
    data_id: int,
    industry: str = "general",
    user_id: int = Depends(lambda: 1)
):
    """Assess financial risks"""
    
    try:
        financial_data = get_financial_data(data_id, user_id)
        if not financial_data:
            raise HTTPException(status_code=404, detail="Financial data not found")
        
        risk_assessor = RiskAssessor(financial_data.processed_data, industry)
        risk_assessment = risk_assessor.assess_all_risks()
        
        return {
            "status": "success",
            "risk_assessment": risk_assessment,
            "overall_risk_level": risk_assessor.get_overall_risk_level()
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error assessing risks: {str(e)}")

@router.post("/credit-score")
async def calculate_credit_score(
    data_id: int,
    industry: str = "general",
    user_id: int = Depends(lambda: 1)
):
    """Calculate credit score and suggest financial products"""
    
    try:
        financial_data = get_financial_data(data_id, user_id)
        if not financial_data:
            raise HTTPException(status_code=404, detail="Financial data not found")
        
        credit_scorer = CreditScorer(financial_data.processed_data, industry)
        credit_score = credit_scorer.calculate_score()
        eligible_products = credit_scorer.get_eligible_products()
        
        return {
            "status": "success",
            "credit_score": credit_score,
            "score_category": credit_scorer.get_score_category(),
            "eligible_products": eligible_products,
            "improvement_suggestions": credit_scorer.get_improvement_suggestions()
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error calculating credit score: {str(e)}")

@router.post("/forecast")
async def generate_forecast(
    data_id: int,
    periods: int = Query(12, ge=1, le=60),
    forecast_type: str = "revenue",
    user_id: int = Depends(lambda: 1)
):
    """Generate financial forecasts"""
    
    try:
        financial_data = get_financial_data(data_id, user_id)
        if not financial_data:
            raise HTTPException(status_code=404, detail="Financial data not found")
        
        forecaster = FinancialForecaster(financial_data.processed_data)
        forecast = forecaster.generate_forecast(
            periods=periods,
            forecast_type=forecast_type
        )
        
        return {
            "status": "success",
            "forecast_type": forecast_type,
            "periods": periods,
            "forecast": forecast,
            "confidence_interval": forecaster.get_confidence_interval()
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating forecast: {str(e)}")