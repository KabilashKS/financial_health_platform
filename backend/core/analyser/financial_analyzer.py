import pandas as pd
import numpy as np
from typing import Dict, List, Any, Optional
import json
from datetime import datetime, timedelta
from enum import Enum

class FinancialMetrics(Enum):
    LIQUIDITY = "liquidity"
    PROFITABILITY = "profitability"
    SOLVENCY = "solvency"
    EFFICIENCY = "efficiency"
    GROWTH = "growth"

class FinancialAnalyzer:
    def __init__(self, financial_data: Dict[str, Any], industry: str = "general"):
        self.data = financial_data
        self.industry = industry
        self.metrics = {}
        self.insights = []
        
    def calculate_all_metrics(self) -> Dict[str, Any]:
        """Calculate comprehensive financial metrics"""
        metrics = {}
        
        # Liquidity Ratios
        metrics.update(self._calculate_liquidity_ratios())
        
        # Profitability Ratios
        metrics.update(self._calculate_profitability_ratios())
        
        # Solvency Ratios
        metrics.update(self._calculate_solvency_ratios())
        
        # Efficiency Ratios
        metrics.update(self._calculate_efficiency_ratios())
        
        # Growth Metrics
        metrics.update(self._calculate_growth_metrics())
        
        # Cash Flow Analysis
        metrics.update(self._analyze_cash_flow())
        
        self.metrics = metrics
        return metrics
    
    def _calculate_liquidity_ratios(self) -> Dict[str, float]:
        """Calculate current ratio, quick ratio, cash ratio"""
        ratios = {}
        
        try:
            # Current Ratio = Current Assets / Current Liabilities
            current_assets = self.data.get('current_assets', 0)
            current_liabilities = self.data.get('current_liabilities', 0)
            if current_liabilities > 0:
                ratios['current_ratio'] = current_assets / current_liabilities
            
            # Quick Ratio = (Current Assets - Inventory) / Current Liabilities
            inventory = self.data.get('inventory', 0)
            if current_liabilities > 0:
                ratios['quick_ratio'] = (current_assets - inventory) / current_liabilities
            
            # Cash Ratio = Cash & Equivalents / Current Liabilities
            cash = self.data.get('cash_and_equivalents', 0)
            if current_liabilities > 0:
                ratios['cash_ratio'] = cash / current_liabilities
        
        except Exception as e:
            print(f"Error calculating liquidity ratios: {e}")
        
        return ratios
    
    def _calculate_profitability_ratios(self) -> Dict[str, float]:
        """Calculate gross margin, net margin, ROA, ROE"""
        ratios = {}
        
        try:
            revenue = self.data.get('revenue', 0)
            cogs = self.data.get('cost_of_goods_sold', 0)
            gross_profit = revenue - cogs
            net_income = self.data.get('net_income', 0)
            total_assets = self.data.get('total_assets', 0)
            equity = self.data.get('equity', 0)
            
            # Gross Margin
            if revenue > 0:
                ratios['gross_margin'] = (gross_profit / revenue) * 100
            
            # Net Margin
            if revenue > 0:
                ratios['net_margin'] = (net_income / revenue) * 100
            
            # Return on Assets (ROA)
            if total_assets > 0:
                ratios['roa'] = (net_income / total_assets) * 100
            
            # Return on Equity (ROE)
            if equity > 0:
                ratios['roe'] = (net_income / equity) * 100
        
        except Exception as e:
            print(f"Error calculating profitability ratios: {e}")
        
        return ratios
    
    def _calculate_solvency_ratios(self) -> Dict[str, float]:
        """Calculate debt-to-equity, interest coverage ratio"""
        ratios = {}
        
        try:
            total_debt = self.data.get('total_debt', 0)
            equity = self.data.get('equity', 0)
            ebit = self.data.get('ebit', 0)  # Earnings Before Interest and Taxes
            interest_expense = self.data.get('interest_expense', 0)
            
            # Debt to Equity Ratio
            if equity > 0:
                ratios['debt_to_equity'] = total_debt / equity
            
            # Interest Coverage Ratio
            if interest_expense > 0:
                ratios['interest_coverage'] = ebit / interest_expense
        
        except Exception as e:
            print(f"Error calculating solvency ratios: {e}")
        
        return ratios
    
    def _calculate_efficiency_ratios(self) -> Dict[str, float]:
        """Calculate inventory turnover, receivables turnover, asset turnover"""
        ratios = {}
        
        try:
            revenue = self.data.get('revenue', 0)
            cogs = self.data.get('cost_of_goods_sold', 0)
            avg_inventory = self.data.get('average_inventory', 0)
            avg_receivables = self.data.get('average_receivables', 0)
            total_assets = self.data.get('total_assets', 0)
            
            # Inventory Turnover
            if avg_inventory > 0:
                ratios['inventory_turnover'] = cogs / avg_inventory
            
            # Receivables Turnover
            if avg_receivables > 0:
                ratios['receivables_turnover'] = revenue / avg_receivables
            
            # Asset Turnover
            if total_assets > 0:
                ratios['asset_turnover'] = revenue / total_assets
        
        except Exception as e:
            print(f"Error calculating efficiency ratios: {e}")
        
        return ratios
    
    def _calculate_growth_metrics(self) -> Dict[str, float]:
        """Calculate revenue growth, profit growth, asset growth"""
        growth = {}
        
        try:
            # These would typically come from time-series data
            current_revenue = self.data.get('revenue', 0)
            previous_revenue = self.data.get('previous_period_revenue', 0)
            current_profit = self.data.get('net_income', 0)
            previous_profit = self.data.get('previous_period_net_income', 0)
            
            # Revenue Growth
            if previous_revenue > 0:
                growth['revenue_growth'] = ((current_revenue - previous_revenue) / previous_revenue) * 100
            
            # Profit Growth
            if previous_profit > 0:
                growth['profit_growth'] = ((current_profit - previous_profit) / previous_profit) * 100
        
        except Exception as e:
            print(f"Error calculating growth metrics: {e}")
        
        return growth
    
    def _analyze_cash_flow(self) -> Dict[str, Any]:
        """Analyze cash flow patterns and sustainability"""
        cash_flow_analysis = {}
        
        try:
            operating_cash = self.data.get('operating_cash_flow', 0)
            investing_cash = self.data.get('investing_cash_flow', 0)
            financing_cash = self.data.get('financing_cash_flow', 0)
            net_cash_flow = operating_cash + investing_cash + financing_cash
            
            cash_flow_analysis['operating_cash_flow'] = operating_cash
            cash_flow_analysis['investing_cash_flow'] = investing_cash
            cash_flow_analysis['financing_cash_flow'] = financing_cash
            cash_flow_analysis['net_cash_flow'] = net_cash_flow
            
            # Cash Flow Coverage
            if operating_cash > 0:
                # Check if operating cash flow covers investing activities
                cash_flow_analysis['cash_flow_coverage'] = operating_cash / abs(investing_cash) if investing_cash < 0 else float('inf')
            
            # Free Cash Flow
            capex = self.data.get('capital_expenditure', 0)
            cash_flow_analysis['free_cash_flow'] = operating_cash - capex
        
        except Exception as e:
            print(f"Error analyzing cash flow: {e}")
        
        return cash_flow_analysis
    
    def generate_health_score(self) -> float:
        """Generate overall financial health score (0-100)"""
        if not self.metrics:
            self.calculate_all_metrics()
        
        score_components = []
        
        # Weighted scoring based on different metrics
        weights = {
            'liquidity': 0.25,
            'profitability': 0.30,
            'solvency': 0.20,
            'efficiency': 0.15,
            'growth': 0.10
        }
        
        # Score liquidity (current ratio ideally between 1.5 and 3)
        current_ratio = self.metrics.get('current_ratio', 1)
        if current_ratio >= 2:
            liquidity_score = 100
        elif current_ratio >= 1.5:
            liquidity_score = 80
        elif current_ratio >= 1:
            liquidity_score = 60
        elif current_ratio >= 0.5:
            liquidity_score = 40
        else:
            liquidity_score = 20
        score_components.append(liquidity_score * weights['liquidity'])
        
        # Score profitability (positive net margin)
        net_margin = self.metrics.get('net_margin', 0)
        if net_margin > 15:
            profitability_score = 100
        elif net_margin > 10:
            profitability_score = 85
        elif net_margin > 5:
            profitability_score = 70
        elif net_margin > 0:
            profitability_score = 50
        else:
            profitability_score = 30
        score_components.append(profitability_score * weights['profitability'])
        
        # Score solvency (debt-to-equity ideally < 2)
        debt_to_equity = self.metrics.get('debt_to_equity', 0)
        if debt_to_equity < 1:
            solvency_score = 100
        elif debt_to_equity < 2:
            solvency_score = 80
        elif debt_to_equity < 3:
            solvency_score = 60
        elif debt_to_equity < 4:
            solvency_score = 40
        else:
            solvency_score = 20
        score_components.append(solvency_score * weights['solvency'])
        
        # Calculate final score
        final_score = sum(score_components)
        return min(100, max(0, final_score))