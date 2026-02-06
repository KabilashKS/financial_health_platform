from typing import Dict, List, Any, Optional
import json

class CreditScorer:
    def __init__(self, financial_data: Dict[str, Any], industry: str = "general"):
        self.data = financial_data
        self.industry = industry
        self.score = 0
        self.category = ""
        
    def calculate_score(self) -> int:
        """Calculate credit score (300-900 scale)"""
        base_score = 650  # Starting score
        
        # Financial ratios component (40%)
        financial_score = self._calculate_financial_component()
        
        # Payment history component (30%)
        payment_score = self._calculate_payment_history_component()
        
        # Business stability component (20%)
        stability_score = self._calculate_stability_component()
        
        # Industry risk component (10%)
        industry_score = self._calculate_industry_component()
        
        # Calculate weighted score
        self.score = int(
            base_score +
            financial_score * 0.4 +
            payment_score * 0.3 +
            stability_score * 0.2 +
            industry_score * 0.1
        )
        
        # Ensure score stays within bounds
        self.score = max(300, min(900, self.score))
        self.category = self._get_score_category(self.score)
        
        return self.score
    
    def _calculate_financial_component(self) -> float:
        """Calculate financial health component"""
        score = 0
        
        # Current ratio
        current_ratio = self.data.get('current_ratio', 1)
        if current_ratio >= 2:
            score += 80
        elif current_ratio >= 1.5:
            score += 60
        elif current_ratio >= 1:
            score += 40
        else:
            score += 10
            
        # Debt-to-equity
        debt_to_equity = self.data.get('debt_to_equity', 0)
        if debt_to_equity <= 1:
            score += 80
        elif debt_to_equity <= 2:
            score += 60
        elif debt_to_equity <= 3:
            score += 40
        else:
            score += 10
            
        # Profitability
        net_margin = self.data.get('net_margin', 0)
        if net_margin >= 15:
            score += 100
        elif net_margin >= 10:
            score += 80
        elif net_margin >= 5:
            score += 60
        elif net_margin >= 0:
            score += 40
        else:
            score += 10
            
        # Cash flow
        operating_cash = self.data.get('operating_cash_flow', 0)
        if operating_cash > 0:
            score += 60
            
        return score / 4  # Average of 4 metrics
    
    def _calculate_payment_history_component(self) -> float:
        """Calculate payment history component"""
        score = 100  # Start with perfect score
        
        # Payment delays (in days)
        payment_delays = self.data.get('payment_delays', 0)
        if payment_delays > 60:
            score -= 80
        elif payment_delays > 30:
            score -= 50
        elif payment_delays > 15:
            score -= 30
            
        # Default history
        defaults = self.data.get('defaults_count', 0)
        if defaults > 0:
            score -= 40 * defaults
            
        # Credit utilization
        credit_utilization = self.data.get('credit_utilization', 0)
        if credit_utilization > 80:
            score -= 40
        elif credit_utilization > 60:
            score -= 20
            
        return max(0, score)
    
    def _calculate_stability_component(self) -> float:
        """Calculate business stability component"""
        score = 0
        
        # Business age (in years)
        business_age = self.data.get('business_age', 0)
        if business_age >= 10:
            score += 100
        elif business_age >= 5:
            score += 80
        elif business_age >= 3:
            score += 60
        elif business_age >= 1:
            score += 40
        else:
            score += 20
            
        # Revenue growth stability
        revenue_growth = self.data.get('revenue_growth', 0)
        if 5 <= revenue_growth <= 30:  # Stable, healthy growth
            score += 80
        elif revenue_growth > 30:  # Very high growth (could be risky)
            score += 60
        elif revenue_growth > 0:  # Positive but low
            score += 50
        else:  # Negative growth
            score += 20
            
        # Industry tenure
        industry_tenure = self.data.get('industry_tenure', 0)
        if industry_tenure >= 5:
            score += 60
            
        return score / 3  # Average of 3 metrics
    
    def _calculate_industry_component(self) -> float:
        """Calculate industry risk component"""
        industry_risk_map = {
            "manufacturing": 70,
            "retail": 60,
            "services": 80,
            "agriculture": 50,
            "logistics": 65,
            "ecommerce": 75,
            "technology": 85,
            "healthcare": 90,
            "construction": 40,
            "hospitality": 55,
            "general": 70
        }
        
        return industry_risk_map.get(self.industry.lower(), 70)
    
    def _get_score_category(self, score: int) -> str:
        if score >= 750:
            return "Excellent"
        elif score >= 700:
            return "Good"
        elif score >= 650:
            return "Fair"
        elif score >= 600:
            return "Below Average"
        else:
            return "Poor"
    
    def get_score_category(self) -> str:
        if not self.score:
            self.calculate_score()
        return self.category
    
    def get_eligible_products(self) -> List[Dict[str, Any]]:
        """Get financial products eligible based on credit score"""
        if not self.score:
            self.calculate_score()
        
        # Mock product data - in production, this would come from a database
        products = [
            {
                "id": 1,
                "provider": "ABC Bank",
                "product_type": "business_loan",
                "name": "SME Growth Loan",
                "interest_rate": "8.5-10.5%",
                "tenure": "12-60 months",
                "amount": "₹10L - ₹2Cr",
                "eligibility_score": 700,
                "features": ["No collateral required", "Quick disbursal", "Flexible repayment"]
            },
            {
                "id": 2,
                "provider": "XYZ NBFC",
                "product_type": "working_capital",
                "name": "Quick Capital Line",
                "interest_rate": "12-15%",
                "tenure": "3-24 months",
                "amount": "₹5L - ₹50L",
                "eligibility_score": 650,
                "features": ["Overdraft facility", "Interest only on utilized amount", "Renewable"]
            },
            {
                "id": 3,
                "provider": "PQR Bank",
                "product_type": "equipment_finance",
                "name": "Equipment Loan",
                "interest_rate": "9-11%",
                "tenure": "24-84 months",
                "amount": "₹5L - ₹5Cr",
                "eligibility_score": 680,
                "features": ["Equipment as collateral", "Moratorium available", "Tax benefits"]
            }
        ]
        
        # Filter products based on credit score
        eligible_products = []
        for product in products:
            if self.score >= product["eligibility_score"]:
                eligible_products.append(product)
                
        return eligible_products
    
    def get_improvement_suggestions(self) -> List[str]:
        """Get suggestions to improve credit score"""
        suggestions = []
        
        if not self.score:
            self.calculate_score()
        
        # Analyze weaknesses and provide suggestions
        current_ratio = self.data.get('current_ratio', 1)
        if current_ratio < 1.5:
            suggestions.append("Improve liquidity by reducing short-term debt or increasing current assets")
            
        debt_to_equity = self.data.get('debt_to_equity', 0)
        if debt_to_equity > 2:
            suggestions.append("Reduce debt levels or increase equity to improve solvency")
            
        net_margin = self.data.get('net_margin', 0)
        if net_margin < 5:
            suggestions.append("Focus on improving profitability through cost optimization or revenue growth")
            
        payment_delays = self.data.get('payment_delays', 0)
        if payment_delays > 30:
            suggestions.append("Improve payment discipline to avoid delays in creditor payments")
            
        # Add general suggestions
        suggestions.append("Maintain consistent revenue growth")
        suggestions.append("Build cash reserves for emergencies")
        suggestions.append("Diversify customer base to reduce dependency")
        
        return suggestions