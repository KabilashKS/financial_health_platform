from fastapi import APIRouter, HTTPException, Depends, Query
from typing import Optional, List
import json

from services.optimization import WorkingCapitalOptimizer
from services.compliance_checker import ComplianceChecker
from services.ai_service import AIService
from database.crud import get_financial_data, get_analysis

router = APIRouter()

@router.get("/health-score")
async def get_health_score(
    analysis_id: Optional[int] = None,
    data_id: Optional[int] = None,
    user_id: int = Depends(lambda: 1)
):
    """Get health score for analysis or latest data"""
    try:
        if analysis_id:
            analysis = get_analysis(None, analysis_id, user_id)  # Pass None for db
            if not analysis:
                raise HTTPException(status_code=404, detail="Analysis not found")
            return {"score": analysis.health_score, "analysis_id": analysis_id}
        elif data_id:
            # This would calculate score on the fly
            financial_data = get_financial_data(None, data_id, user_id)
            if not financial_data:
                raise HTTPException(status_code=404, detail="Financial data not found")
            
            # In production, you'd use the analyzer
            return {"score": 75, "data_id": data_id, "note": "Mock score"}
        else:
            # Get latest analysis
            # This is simplified - in production, query database
            return {"score": 75, "note": "Mock latest score"}
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting health score: {str(e)}")

@router.get("/metrics")
async def get_metrics(
    data_id: int,
    user_id: int = Depends(lambda: 1)
):
    """Get financial metrics for data"""
    try:
        financial_data = get_financial_data(None, data_id, user_id)
        if not financial_data:
            raise HTTPException(status_code=404, detail="Financial data not found")
        
        # In production, calculate metrics
        mock_metrics = {
            "current_ratio": 1.8,
            "quick_ratio": 1.2,
            "debt_to_equity": 0.8,
            "net_margin": 12.5,
            "roa": 8.2,
            "roe": 15.3
        }
        
        return {"data_id": data_id, "metrics": mock_metrics}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting metrics: {str(e)}")

@router.get("/working-capital")
async def analyze_working_capital(
    data_id: int,
    user_id: int = Depends(lambda: 1)
):
    """Analyze working capital efficiency"""
    try:
        financial_data = get_financial_data(None, data_id, user_id)
        if not financial_data:
            raise HTTPException(status_code=404, detail="Financial data not found")
        
        optimizer = WorkingCapitalOptimizer(financial_data.processed_data)
        analysis = optimizer.analyze_working_capital()
        suggestions = optimizer.optimize_working_capital()
        savings = optimizer.calculate_potential_savings()
        
        return {
            "analysis": analysis,
            "suggestions": suggestions,
            "potential_savings": savings
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing working capital: {str(e)}")

@router.get("/compliance")
async def check_compliance(
    data_id: int,
    business_type: str = "private",
    user_id: int = Depends(lambda: 1)
):
    """Check compliance status"""
    try:
        financial_data = get_financial_data(None, data_id, user_id)
        if not financial_data:
            raise HTTPException(status_code=404, detail="Financial data not found")
        
        checker = ComplianceChecker(financial_data.processed_data, business_type)
        compliance = checker.check_all_compliance()
        calendar = checker.generate_compliance_calendar()
        
        return {
            "compliance_status": compliance,
            "compliance_calendar": calendar,
            "issues": checker.compliance_issues
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error checking compliance: {str(e)}")

@router.get("/recommendations")
async def get_recommendations(
    data_id: int,
    industry: str = "general",
    language: str = "en",
    user_id: int = Depends(lambda: 1)
):
    """Get AI-powered recommendations"""
    try:
        financial_data = get_financial_data(None, data_id, user_id)
        if not financial_data:
            raise HTTPException(status_code=404, detail="Financial data not found")
        
        # Get metrics first
        mock_metrics = {
            "current_ratio": 1.8,
            "quick_ratio": 1.2,
            "debt_to_equity": 0.8,
            "net_margin": 12.5
        }
        
        ai_service = AIService()
        recommendations = ai_service.generate_recommendations({
            "metrics": mock_metrics,
            "industry": industry,
            "business_data": financial_data.processed_data
        })
        
        return {
            "data_id": data_id,
            "recommendations": recommendations,
            "count": len(recommendations)
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting recommendations: {str(e)}")