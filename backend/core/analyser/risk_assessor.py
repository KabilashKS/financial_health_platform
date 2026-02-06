from typing import Dict, List, Any
import numpy as np

class RiskAssessor:
    def __init__(self, financial_data: Dict[str, Any], industry: str = "general"):
        self.data = financial_data
        self.industry = industry
        self.risks = {}
        
    def assess_all_risks(self) -> Dict[str, Any]:
        """Assess all types of financial risks"""
        risks = {}
        
        risks['liquidity_risk'] = self._assess_liquidity_risk()
        risks['solvency_risk'] = self._assess_solvency_risk()
        risks['profitability_risk'] = self._assess_profitability_risk()
        risks['operational_risk'] = self._assess_operational_risk()
        risks['market_risk'] = self._assess_market_risk()
        risks['credit_risk'] = self._assess_credit_risk()
        
        self.risks = risks
        return risks
    
    def _assess_liquidity_risk(self) -> Dict[str, Any]:
        """Assess liquidity risk"""
        risk_score = 0
        issues = []
        
        current_ratio = self.data.get('current_ratio', 1)
        quick_ratio = self.data.get('quick_ratio', 1)
        cash_ratio = self.data.get('cash_ratio', 0)
        
        if current_ratio < 1:
            risk_score += 80
            issues.append("Current ratio below 1 indicates potential liquidity issues")
        elif current_ratio < 1.5:
            risk_score += 40
            issues.append("Current ratio is below optimal level of 1.5-2")
        
        if quick_ratio < 0.5:
            risk_score += 60
            issues.append("Quick ratio very low, limited liquid assets")
            
        if cash_ratio < 0.2:
            risk_score += 30
            issues.append("Cash reserves are low")
            
        return {
            'score': min(100, risk_score),
            'level': self._get_risk_level(risk_score),
            'issues': issues,
            'metrics': {
                'current_ratio': current_ratio,
                'quick_ratio': quick_ratio,
                'cash_ratio': cash_ratio
            }
        }
    
    def _assess_solvency_risk(self) -> Dict[str, Any]:
        """Assess solvency/leverage risk"""
        risk_score = 0
        issues = []
        
        debt_to_equity = self.data.get('debt_to_equity', 0)
        interest_coverage = self.data.get('interest_coverage', 0)
        
        if debt_to_equity > 3:
            risk_score += 90
            issues.append("Very high debt-to-equity ratio (>3)")
        elif debt_to_equity > 2:
            risk_score += 60
            issues.append("High debt-to-equity ratio (>2)")
        elif debt_to_equity > 1:
            risk_score += 30
            issues.append("Moderate debt level")
            
        if interest_coverage < 1.5:
            risk_score += 70
            issues.append("Low interest coverage ratio, difficulty covering interest payments")
        elif interest_coverage < 3:
            risk_score += 40
            issues.append("Interest coverage could be improved")
            
        return {
            'score': min(100, risk_score),
            'level': self._get_risk_level(risk_score),
            'issues': issues,
            'metrics': {
                'debt_to_equity': debt_to_equity,
                'interest_coverage': interest_coverage
            }
        }
    
    def _assess_profitability_risk(self) -> Dict[str, Any]:
        """Assess profitability risk"""
        risk_score = 0
        issues = []
        
        net_margin = self.data.get('net_margin', 0)
        roa = self.data.get('roa', 0)
        roe = self.data.get('roe', 0)
        
        if net_margin < 0:
            risk_score += 100
            issues.append("Negative net margin - business is losing money")
        elif net_margin < 5:
            risk_score += 60
            issues.append("Low net margin (<5%) - thin profitability")
        elif net_margin < 10:
            risk_score += 30
            issues.append("Moderate net margin - could be improved")
            
        if roa < 0:
            risk_score += 80
            issues.append("Negative return on assets")
        elif roa < 5:
            risk_score += 40
            issues.append("Low return on assets")
            
        return {
            'score': min(100, risk_score),
            'level': self._get_risk_level(risk_score),
            'issues': issues,
            'metrics': {
                'net_margin': net_margin,
                'roa': roa,
                'roe': roe
            }
        }
    
    def _assess_operational_risk(self) -> Dict[str, Any]:
        """Assess operational efficiency risk"""
        risk_score = 0
        issues = []
        
        inventory_turnover = self.data.get('inventory_turnover', 0)
        receivables_turnover = self.data.get('receivables_turnover', 0)
        asset_turnover = self.data.get('asset_turnover', 0)
        
        if inventory_turnover < 2 and 'inventory' in self.data:
            risk_score += 50
            issues.append("Low inventory turnover - potential overstocking")
            
        if receivables_turnover < 6:
            risk_score += 40
            issues.append("Slow receivables collection - cash flow impact")
            
        if asset_turnover < 0.5:
            risk_score += 30
            issues.append("Low asset utilization efficiency")
            
        return {
            'score': min(100, risk_score),
            'level': self._get_risk_level(risk_score),
            'issues': issues,
            'metrics': {
                'inventory_turnover': inventory_turnover,
                'receivables_turnover': receivables_turnover,
                'asset_turnover': asset_turnover
            }
        }
    
    def _assess_market_risk(self) -> Dict[str, Any]:
        """Assess market/external risk"""
        risk_score = 0
        issues = []
        
        revenue_growth = self.data.get('revenue_growth', 0)
        market_share = self.data.get('market_share', 0)
        
        if revenue_growth < 0:
            risk_score += 70
            issues.append("Negative revenue growth - market challenges")
        elif revenue_growth < 5:
            risk_score += 30
            issues.append("Slow revenue growth")
            
        # Industry-specific risk factors could be added here
        if self.industry == "retail":
            risk_score += 20
            issues.append("Retail sector faces high competition and margin pressure")
            
        return {
            'score': min(100, risk_score),
            'level': self._get_risk_level(risk_score),
            'issues': issues,
            'metrics': {
                'revenue_growth': revenue_growth,
                'market_share': market_share
            }
        }
    
    def _assess_credit_risk(self) -> Dict[str, Any]:
        """Assess credit/default risk"""
        risk_score = 0
        issues = []
        
        current_ratio = self.data.get('current_ratio', 1)
        debt_to_equity = self.data.get('debt_to_equity', 0)
        interest_coverage = self.data.get('interest_coverage', 0)
        
        if current_ratio < 1 and debt_to_equity > 2:
            risk_score += 90
            issues.append("High credit risk: Poor liquidity with high leverage")
        elif interest_coverage < 1:
            risk_score += 80
            issues.append("Cannot cover interest payments from earnings")
            
        # Payment history (would come from external data)
        payment_delays = self.data.get('payment_delays', 0)
        if payment_delays > 30:
            risk_score += 60
            issues.append("Frequent payment delays")
            
        return {
            'score': min(100, risk_score),
            'level': self._get_risk_level(risk_score),
            'issues': issues,
            'metrics': {
                'current_ratio': current_ratio,
                'debt_to_equity': debt_to_equity,
                'interest_coverage': interest_coverage,
                'payment_delays': payment_delays
            }
        }
    
    def _get_risk_level(self, score: float) -> str:
        if score >= 70:
            return "High"
        elif score >= 40:
            return "Medium"
        else:
            return "Low"
    
    def get_overall_risk_level(self) -> str:
        """Calculate overall risk level"""
        if not self.risks:
            self.assess_all_risks()
        
        total_score = 0
        for risk_type, risk_data in self.risks.items():
            total_score += risk_data['score']
        
        avg_score = total_score / len(self.risks) if self.risks else 0
        
        if avg_score >= 60:
            return "High"
        elif avg_score >= 30:
            return "Medium"
        else:
            return "Low"