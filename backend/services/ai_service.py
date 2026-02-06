import openai
from typing import Dict, List, Optional
import json
from app.core.config import settings

class AIInsightsGenerator:
    def __init__(self):
        self.openai_api_key = settings.OPENAI_API_KEY
        if self.openai_api_key:
            openai.api_key = self.openai_api_key
    
    def generate_insights(self, analysis_data: Dict, business_context: Dict) -> Dict:
        """Generate AI-powered business insights"""
        insights = {
            "executive_summary": self._generate_executive_summary(analysis_data, business_context),
            "key_findings": self._generate_key_findings(analysis_data),
            "strategic_recommendations": self._generate_recommendations(analysis_data, business_context),
            "risk_mitigation": self._generate_risk_mitigation_strategies(analysis_data),
            "growth_opportunities": self._identify_growth_opportunities(analysis_data, business_context)
        }
        
        return insights
    
    def _generate_executive_summary(self, analysis: Dict, context: Dict) -> str:
        """Generate executive summary using AI"""
        if not self.openai_api_key:
            return self._fallback_executive_summary(analysis, context)
        
        prompt = f"""
        Generate an executive summary for a business financial health report.
        
        Business Context:
        - Industry: {context.get('industry', 'Unknown')}
        - Business Type: {context.get('business_type', 'Unknown')}
        - Years in Operation: {context.get('years_operation', 'Unknown')}
        
        Financial Analysis:
        - Health Score: {analysis.get('health_score', 0)}/100
        - Revenue: ${analysis.get('revenue', 0):,.2f}
        - Net Profit Margin: {analysis.get('profitability_ratios', {}).get('net_margin', 0)*100:.1f}%
        - Current Ratio: {analysis.get('liquidity_ratios', {}).get('current_ratio', 0):.2f}
        - Debt to Equity: {analysis.get('solvency_ratios', {}).get('debt_to_equity', 0):.2f}
        
        Key Strengths: {', '.join(analysis.get('strengths', []))}
        Key Weaknesses: {', '.join([w['issue'] for w in analysis.get('weaknesses', [])])}
        
        Please provide a concise executive summary highlighting:
        1. Overall financial health
        2. Key strengths
        3. Critical areas for improvement
        4. Top recommendations
        """
        
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a financial analyst providing insights for SME businesses."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.7
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"OpenAI API error: {e}")
            return self._fallback_executive_summary(analysis, context)
    
    def _fallback_executive_summary(self, analysis: Dict, context: Dict) -> str:
        """Fallback executive summary if AI is unavailable"""
        health_score = analysis.get('health_score', 0)
        
        if health_score >= 80:
            status_desc = "excellent financial health"
        elif health_score >= 60:
            status_desc = "good financial health"
        elif health_score >= 40:
            status_desc = "moderate financial health"
        else:
            status_desc = "challenging financial position"
        
        return f"""
        The business demonstrates {status_desc} with a score of {health_score}/100.
        Operating in the {context.get('industry', '')} sector, key financial metrics indicate
        {analysis.get('liquidity_ratios', {}).get('current_ratio', 0):.2f} current ratio and
        {analysis.get('profitability_ratios', {}).get('net_margin', 0)*100:.1f}% net profit margin.
        Primary areas for improvement include working capital optimization and cost management.
        """
    
    def _generate_key_findings(self, analysis: Dict) -> List[Dict]:
        """Generate key findings from analysis"""
        findings = []
        
        # Liquidity findings
        current_ratio = analysis.get('liquidity_ratios', {}).get('current_ratio', 0)
        if current_ratio < 1.0:
            findings.append({
                "category": "Liquidity",
                "finding": "Low liquidity position",
                "impact": "High",
                "description": f"Current ratio of {current_ratio:.2f} indicates potential difficulty meeting short-term obligations"
            })
        elif current_ratio > 2.5:
            findings.append({
                "category": "Liquidity",
                "finding": "Excess liquidity",
                "impact": "Medium",
                "description": "Consider deploying excess cash for growth or investment"
            })
        
        # Profitability findings
        net_margin = analysis.get('profitability_ratios', {}).get('net_margin', 0)
        if net_margin < 0.05:
            findings.append({
                "category": "Profitability",
                "finding": "Low profitability",
                "impact": "High",
                "description": f"Net margin of {net_margin*100:.1f}% is below industry standards"
            })
        
        # Efficiency findings
        asset_turnover = analysis.get('efficiency_ratios', {}).get('asset_turnover', 0)
        if asset_turnover < 0.5:
            findings.append({
                "category": "Efficiency",
                "finding": "Low asset utilization",
                "impact": "Medium",
                "description": "Assets not generating sufficient revenue"
            })
        
        return findings
    
    def _generate_recommendations(self, analysis: Dict, context: Dict) -> List[Dict]:
        """Generate strategic recommendations"""
        recommendations = []
        
        industry = context.get('industry', '').lower()
        
        # Cost optimization recommendations
        if analysis.get('profitability_ratios', {}).get('gross_margin', 0) < 0.3:
            recommendations.append({
                "area": "Cost Management",
                "recommendation": "Review supplier contracts and negotiate better terms",
                "rationale": "Low gross margin indicates high cost of goods sold",
                "expected_impact": "Improve gross margin by 3-5%",
                "priority": "High",
                "timeline": "3-6 months"
            })
        
        # Working capital recommendations
        if analysis.get('liquidity_ratios', {}).get('current_ratio', 0) < 1.5:
            recommendations.append({
                "area": "Working Capital",
                "recommendation": "Implement stricter credit control and collection procedures",
                "rationale": "Improve cash conversion cycle",
                "expected_impact": "Reduce days sales outstanding by 15-20 days",
                "priority": "High",
                "timeline": "1-3 months"
            })
        
        # Industry-specific recommendations
        if industry == "retail":
            recommendations.append({
                "area": "Inventory Management",
                "recommendation": "Implement inventory optimization system",
                "rationale": "Reduce stockouts and excess inventory",
                "expected_impact": "Improve inventory turnover by 20%",
                "priority": "Medium",
                "timeline": "6-12 months"
            })
        
        return recommendations
    
    def _generate_risk_mitigation_strategies(self, analysis: Dict) -> List[Dict]:
        """Generate risk mitigation strategies"""
        strategies = []
        
        # Market risk mitigation
        strategies.append({
            "risk_type": "Market Volatility",
            "strategy": "Diversify revenue streams",
            "action_items": [
                "Identify new customer segments",
                "Develop complementary products/services",
                "Explore new geographic markets"
            ],
            "responsibility": "Business Development",
            "timeline": "6-12 months"
        })
        
        # Financial risk mitigation
        if analysis.get('solvency_ratios', {}).get('debt_to_equity', 0) > 1.5:
            strategies.append({
                "risk_type": "Financial Leverage",
                "strategy": "Reduce debt burden",
                "action_items": [
                    "Refinance high-interest debt",
                    "Increase equity financing",
                    "Implement profit retention policy"
                ],
                "responsibility": "Finance Department",
                "timeline": "3-6 months"
            })
        
        return strategies
    
    def _identify_growth_opportunities(self, analysis: Dict, context: Dict) -> List[Dict]:
        """Identify growth opportunities"""
        opportunities = []
        
        # Based on financial strength
        if analysis.get('health_score', 0) > 70:
            opportunities.append({
                "type": "Expansion",
                "opportunity": "Market expansion",
                "description": "Strong financial position supports geographic or product line expansion",
                "potential_impact": "20-30% revenue growth",
                "investment_required": "Medium",
                "timeframe": "12-18 months"
            })
        
        # Based on industry trends
        industry = context.get('industry', '')
        if industry.lower() in ['e-commerce', 'technology']:
            opportunities.append({
                "type": "Digital Transformation",
                "opportunity": "E-commerce platform enhancement",
                "description": "Upgrade online presence to capture digital-first customers",
                "potential_impact": "15-25% online revenue increase",
                "investment_required": "Low-Medium",
                "timeframe": "6-12 months"
            })
        
        return opportunities
    
    def generate_investor_report(self, analysis: Dict, business_info: Dict) -> Dict:
        """Generate investor-ready report"""
        report = {
            "company_overview": {
                "name": business_info.get('name', ''),
                "industry": business_info.get('industry', ''),
                "founding_year": business_info.get('founding_year', ''),
                "mission": business_info.get('mission', '')
            },
            "financial_highlights": {
                "revenue_growth": analysis.get('trend_analysis', {}).get('revenue_growth_trend', {}).get('avg_growth', 0),
                "profitability": analysis.get('profitability_ratios', {}).get('net_margin', 0),
                "financial_health": analysis.get('health_score', 0)
            },
            "investment_thesis": self._generate_investment_thesis(analysis, business_info),
            "use_of_funds": self._suggest_fund_utilization(analysis),
            "financial_projections": analysis.get('forecast_data', {}),
            "risk_factors": analysis.get('risk_factors', []),
            "exit_strategy": self._suggest_exit_strategies(business_info)
        }
        
        return report
    
    def _generate_investment_thesis(self, analysis: Dict, business_info: Dict) -> str:
        """Generate investment thesis"""
        strengths = analysis.get('strengths', [])
        opportunities = self._identify_growth_opportunities(analysis, business_info)
        
        thesis_points = [
            f"Strong {', '.join(strengths[:2])}" if strengths else "Solid business fundamentals",
            f"Growth potential in {business_info.get('industry', 'the sector')}",
            "Clear path to profitability and scalability"
        ]
        
        return f"""
        This investment opportunity presents a compelling case based on:
        1. {thesis_points[0]}
        2. {thesis_points[1]}
        3. {thesis_points[2]}
        
        The business demonstrates robust financial metrics with significant upside potential.
        """
    
    def _suggest_fund_utilization(self, analysis: Dict) -> List[Dict]:
        """Suggest how investment funds should be utilized"""
        utilizations = [
            {
                "category": "Growth Capital",
                "percentage": 40,
                "purpose": "Market expansion and sales team building",
                "expected_roi": "25-35%"
            },
            {
                "category": "Technology Investment",
                "percentage": 30,
                "purpose": "Digital infrastructure and automation",
                "expected_roi": "20-30%"
            },
            {
                "category": "Working Capital",
                "percentage": 20,
                "purpose": "Inventory and receivables financing",
                "expected_roi": "15-25%"
            },
            {
                "category": "Contingency Reserve",
                "percentage": 10,
                "purpose": "Risk mitigation and unexpected opportunities",
                "expected_roi": "N/A"
            }
        ]import openai
from typing import Dict, List, Any, Optional
import json
from config import settings

class AIService:
    def __init__(self):
        openai.api_key = settings.OPENAI_API_KEY
        self.model = "gpt-4"  # or "claude-3-opus-20240229" for Claude
        
    def generate_insights(self, metrics: Dict[str, Any], industry: str, language: str = "en") -> Dict[str, Any]:
        """Generate AI-powered insights from financial metrics"""
        
        prompt = f"""
        Analyze the following financial metrics for a {industry} business and provide:
        1. Key strengths
        2. Major risks
        3. Immediate actions needed
        4. Long-term recommendations
        
        Metrics:
        {json.dumps(metrics, indent=2)}
        
        Provide response in {language} language.
        """
        
        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a financial advisor specializing in SME businesses."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            
            insights = response.choices[0].message.content
            return self._parse_insights(insights)
            
        except Exception as e:
            print(f"Error generating AI insights: {e}")
            return self._get_default_insights(language)
    
    def generate_recommendations(self, analysis_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate personalized recommendations"""
        
        prompt = f"""
        Based on this financial analysis, provide specific, actionable recommendations:
        
        {json.dumps(analysis_data, indent=2)}
        
        For each recommendation, include:
        - Priority (High/Medium/Low)
        - Estimated impact
        - Implementation difficulty
        - Timeline
        """
        
        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "Provide practical business recommendations."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1500
            )
            
            recommendations = response.choices[0].message.content
            return self._parse_recommendations(recommendations)
            
        except Exception as e:
            print(f"Error generating recommendations: {e}")
            return []
    
    def _parse_insights(self, raw_insights: str) -> Dict[str, Any]:
        """Parse AI response into structured insights"""
        # This would parse the AI response into a structured format
        return {
            "summary": raw_insights[:500],
            "full_analysis": raw_insights,
            "key_points": self._extract_key_points(raw_insights)
        }
    
    def _parse_recommendations(self, raw_recommendations: str) -> List[Dict[str, Any]]:
        """Parse AI response into structured recommendations"""
        recommendations = []
        
        # Simple parsing - in production would be more sophisticated
        lines = raw_recommendations.split('\n')
        current_rec = {}
        
        for line in lines:
            line = line.strip()
            if line.startswith('**'):
                if current_rec:
                    recommendations.append(current_rec)
                current_rec = {"title": line.replace('**', '').strip()}
            elif line.startswith('- Priority:'):
                current_rec['priority'] = line.split(':')[1].strip()
            elif line.startswith('- Impact:'):
                current_rec['impact'] = line.split(':')[1].strip()
            elif line.startswith('- Difficulty:'):
                current_rec['difficulty'] = line.split(':')[1].strip()
        
        if current_rec:
            recommendations.append(current_rec)
        
        return recommendations
    
    def _get_default_insights(self, language: str) -> Dict[str, Any]:
        """Fallback insights if AI service fails"""
        if language == "hi":
            return {
                "summary": "वित्तीय डेटा का विश्लेषण पूरा हो गया है। कृपया विस्तृत रिपोर्ट देखें।",
                "key_points": ["मूल विश्लेषण उपलब्ध है"]
            }
        else:
            return {
                "summary": "Financial analysis completed. Please review the detailed report.",
                "key_points": ["Basic analysis available"]
            }
        
        return utilizations
    
    def _suggest_exit_strategies(self, business_info: Dict) -> List[str]:
        """Suggest potential exit strategies"""
        strategies = [
            "Strategic acquisition by larger industry player",
            "IPO in 3-5 years based on growth trajectory",
            "Management buyout option",
            "Merger with complementary business"
        ]
        
        return strategies