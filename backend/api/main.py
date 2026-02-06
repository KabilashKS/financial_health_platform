# backend/api/main.py
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, Response
import uvicorn
import os
import aiofiles
from typing import List
from datetime import datetime
import json
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
import PyPDF2
import io

def create_pdf_report(report_data: dict, report_type: str) -> bytes:
    """Generate PDF report from data"""
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=30,
        alignment=TA_CENTER,
        textColor=colors.HexColor('#1e3a8a')
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        spaceAfter=12,
        textColor=colors.HexColor('#374151')
    )
    
    subheading_style = ParagraphStyle(
        'CustomSubHeading',
        parent=styles['Heading3'],
        fontSize=14,
        spaceAfter=8,
        textColor=colors.HexColor('#4b5563')
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=11,
        spaceAfter=6,
        textColor=colors.HexColor('#374151')
    )
    
    content = []
    
    # Title
    content.append(Paragraph(report_data.get('type', 'Financial Report'), title_style))
    content.append(Spacer(1, 20))
    
    # Report Info
    report_info = [
        ['Report ID:', report_data.get('report_id', 'N/A')],
        ['Generated:', report_data.get('generated_at', 'N/A')[:19]],
        ['Type:', report_data.get('type', 'N/A')]
    ]
    
    info_table = Table(report_info, colWidths=[2*inch, 4*inch])
    info_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f3f4f6')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#e5e7eb'))
    ]))
    
    content.append(info_table)
    content.append(Spacer(1, 20))
    
    # Executive Summary
    if 'executive_summary' in report_data:
        content.append(Paragraph('Executive Summary', heading_style))
        summary = report_data['executive_summary']
        for key, value in summary.items():
            content.append(Paragraph(f"<b>{key.replace('_', ' ').title()}:</b> {value}", normal_style))
        content.append(Spacer(1, 15))
    
    # Financial Metrics with detailed explanations
    if 'metrics' in report_data:
        content.append(Paragraph('Financial Metrics', heading_style))
        metrics = report_data['metrics']
        
        # Create detailed explanations based on report type
        if report_type == "health":
            explanations = {
                "स्वास्थ्य स्कोर": "यह स्कोर आपके व्यवसाय के समग्र वित्तीय स्वास्थ्य का प्रतिनिधित्व करता है। 75+ उत्कृष्ट माना जाता है।" if report_type == "hindi" else 
                               "This score represents your business's overall financial health. 75+ is considered excellent.",
                "चालू अनुपात": "यह आपकी अल्पकालिक देयताओं को पूरा करने की क्षमता दर्शाता है। 1.5-2.0 आदर्श है।" if report_type == "hindi" else 
                               "This indicates your ability to meet short-term obligations. 1.5-2.0 is ideal.",
                "लाभ मार्जिन": "यह दर्शाता है कि प्रत्येक रुपये की बिक्री पर कितना लाभ हो रहा है।" if report_type == "hindi" else 
                               "This shows how much profit you make on each rupee of sales.",
                "नकदी प्रवाह": "यह आपके व्यवसाय के परिचालन के लिए उपलब्ध नकदी दर्शाता है।" if report_type == "hindi" else 
                               "This shows the cash available for your business operations.",
                "जोखिम स्तर": "यह आपके व्यवसाय के वित्तीय जोखिम का स्तर दर्शाता है।" if report_type == "hindi" else 
                               "This indicates the level of financial risk in your business."
            }
        else:
            explanations = {
                "Health Score": "This score represents your business's overall financial health. 75+ is considered excellent.",
                "Current Ratio": "This indicates your ability to meet short-term obligations. 1.5-2.0 is ideal.",
                "Profit Margin": "This shows how much profit you make on each rupee of sales.",
                "Cash Flow": "This shows the cash available for your business operations.",
                "Risk Level": "This indicates the level of financial risk in your business."
            }
        
        for metric, value in metrics.items():
            content.append(Paragraph(f"<b>{metric}:</b> {value}", subheading_style))
            if metric in explanations:
                content.append(Paragraph(explanations[metric], normal_style))
            content.append(Spacer(1, 10))
        content.append(Spacer(1, 15))
    
    # Financial Highlights for investor report
    if 'financial_highlights' in report_data:
        content.append(Paragraph('Financial Highlights', heading_style))
        highlights = report_data['financial_highlights']
        
        explanations = {
            "annual_revenue": "Total revenue generated in the current fiscal year.",
            "ebitda": "Earnings Before Interest, Taxes, Depreciation, and Amortization.",
            "net_profit": "Profit after all expenses and taxes have been deducted.",
            "roi": "Return on Investment - measures the efficiency of your investments.",
            "break_even_point": "The point at which revenues equal costs."
        }
        
        for key, value in highlights.items():
            content.append(Paragraph(f"<b>{key.replace('_', ' ').title()}:</b> {value}", subheading_style))
            if key in explanations:
                content.append(Paragraph(explanations[key], normal_style))
            content.append(Spacer(1, 10))
        content.append(Spacer(1, 15))
    
    # Key Metrics
    if 'key_metrics' in report_data:
        content.append(Paragraph('Key Performance Indicators', heading_style))
        metrics = report_data['key_metrics']
        
        explanations = {
            "customer_acquisition_cost": "Cost to acquire one new customer.",
            "lifetime_value": "Total revenue a business can expect from a single customer.",
            "churn_rate": "Percentage of customers who stop using your service.",
            "monthly_active_users": "Number of unique users who engage with your platform monthly."
        }
        
        for key, value in metrics.items():
            content.append(Paragraph(f"<b>{key.replace('_', ' ').title()}:</b> {value}", subheading_style))
            if key in explanations:
                content.append(Paragraph(explanations[key], normal_style))
            content.append(Spacer(1, 10))
        content.append(Spacer(1, 15))
    
    # Analysis Section
    if 'analysis' in report_data:
        content.append(Paragraph('Financial Analysis', heading_style))
        analysis = report_data['analysis']
        
        for section, items in analysis.items():
            content.append(Paragraph(f"<b>{section.replace('_', ' ').title()}:</b>", subheading_style))
            if isinstance(items, list):
                for item in items:
                    content.append(Paragraph(f"• {item}", normal_style))
            else:
                content.append(Paragraph(str(items), normal_style))
            content.append(Spacer(1, 8))
        content.append(Spacer(1, 15))
    
    # Recommendations with detailed explanations
    if 'recommendations' in report_data:
        content.append(Paragraph('Recommendations', heading_style))
        recommendations = report_data['recommendations']
        
        # Add detailed explanations for recommendations
        if report_type == "hindi":
            detailed_recommendations = {
                "कामकाजी पूंजी प्रबंधन को अनुकूलित करें": "अपने इन्वेंट्री, देय खाते और प्राप्य खातों का प्रभावी प्रबंधन करके नकदी प्रवाह में सुधार करें।",
                "लागत कम करने के लिए व्यय श्रेणियों की समीक्षा करें": "अनावश्यक खर्चों की पहचान करें और बिना गुणवत्ता प्रभावित किए लागत में कटौती करें।",
                "राजस्व धाराओं में विविधता लाने पर विचार करें": "नए उत्पादों या सेवाओं की पेशकश करके और नए बाजारों में प्रवेश करके आय के स्रोतों को विविधतापूर्ण बनाएं।"
            }
        else:
            detailed_recommendations = {
                "Optimize working capital management": "Improve cash flow by effectively managing inventory, accounts payable, and accounts receivable.",
                "Review expense categories for cost reduction": "Identify unnecessary expenses and reduce costs without compromising quality.",
                "Consider diversifying revenue streams": "Diversify income sources by offering new products or services and entering new markets."
            }
        
        for i, rec in enumerate(recommendations, 1):
            content.append(Paragraph(f"{i}. <b>{rec}</b>", subheading_style))
            if rec in detailed_recommendations:
                content.append(Paragraph(detailed_recommendations[rec], normal_style))
            content.append(Spacer(1, 12))
    
    # Footer
    content.append(Spacer(1, 30))
    content.append(Paragraph("This report was generated automatically by SME Financial Health Platform. For detailed consultation, please contact your financial advisor.", 
                           ParagraphStyle('Footer', parent=styles['Normal'], fontSize=9, alignment=TA_CENTER, textColor=colors.grey)))
    
    doc.build(content)
    buffer.seek(0)
    return buffer.getvalue()

def extract_text_from_pdf(pdf_content: bytes) -> str:
    """Extract text from uploaded PDF"""
    try:
        pdf_file = io.BytesIO(pdf_content)
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        return f"Error extracting PDF text: {str(e)}"

def analyze_financial_text(text: str) -> dict:
    """Analyze extracted financial text"""
    # Simple keyword-based analysis
    analysis = {
        "revenue_indicators": [],
        "expense_indicators": [],
        "risk_factors": [],
        "strengths": [],
        "recommendations": []
    }
    
    text_lower = text.lower()
    
    # Revenue indicators
    revenue_keywords = ['revenue', 'sales', 'income', 'turnover', 'growth']
    for keyword in revenue_keywords:
        if keyword in text_lower:
            analysis["revenue_indicators"].append(f"Found {keyword} references")
    
    # Expense indicators
    expense_keywords = ['expense', 'cost', 'loss', 'debt', 'liability']
    for keyword in expense_keywords:
        if keyword in text_lower:
            analysis["expense_indicators"].append(f"Found {keyword} references")
    
    # Risk factors
    risk_keywords = ['risk', 'decline', 'decrease', 'negative', 'default']
    for keyword in risk_keywords:
        if keyword in text_lower:
            analysis["risk_factors"].append(f"Identified {keyword} concerns")
    
    # Generate recommendations based on analysis
    if analysis["revenue_indicators"]:
        analysis["strengths"].append("Revenue streams identified")
        analysis["recommendations"].append("Focus on revenue optimization strategies")
    
    if analysis["expense_indicators"]:
        analysis["recommendations"].append("Review and optimize cost structure")
    
    if analysis["risk_factors"]:
        analysis["recommendations"].append("Implement risk mitigation measures")
    
    return analysis

app = FastAPI(
    title="SME Financial Health Platform",
    description="AI-powered financial analysis for SMEs",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "SME Financial Health Platform API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "1.0.0"}

# Simple financial analysis endpoint
@app.post("/api/analyze")
async def analyze_financials(data: dict):
    """Simple financial analysis endpoint"""
    try:
        revenue = data.get("revenue", 0)
        expenses = data.get("expenses", 0)
        assets = data.get("assets", 0)
        liabilities = data.get("liabilities", 0)
        
        # Calculate metrics
        profit = revenue - expenses
        margin = (profit / revenue * 100) if revenue > 0 else 0
        current_ratio = assets / liabilities if liabilities > 0 else 0
        
        # Health score
        health_score = min(100, (margin * 0.5) + (current_ratio * 20))
        
        return {
            "analysis": {
                "revenue": revenue,
                "expenses": expenses,
                "profit": profit,
                "profit_margin": round(margin, 2),
                "current_ratio": round(current_ratio, 2),
                "health_score": round(health_score, 2)
            },
            "recommendations": [
                "Focus on cost reduction" if margin < 10 else "Good profitability",
                "Improve liquidity" if current_ratio < 1.5 else "Healthy liquidity",
                "Consider growth investments" if margin > 15 else "Focus on efficiency"
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/analyze")
async def get_analysis():
    """Get demo analysis data"""
    return {
        "health_score": 75,
        "analysis": {
            "revenue": 150000,
            "expenses": 105000,
            "profit": 45000,
            "profit_margin": 30.0,
            "current_ratio": 2.5,
            "health_score": 75.0
        }
    }

@app.get("/demo-data")
async def get_demo_data():
    """Get demo data for charts"""
    return {
        "months": ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
        "revenue": [100000, 120000, 115000, 130000, 140000, 150000],
        "expenses": [80000, 85000, 90000, 95000, 100000, 105000],
        "profit": [20000, 35000, 25000, 35000, 40000, 45000],
        "ratios": {
            "Current Ratio": "2.5",
            "Debt to Equity": "0.8", 
            "Gross Margin": "25.5%",
            "ROI": "18.2%"
        }
    }

@app.get("/hindi-terms")
async def get_hindi_terms():
    """Get Hindi financial terms"""
    return {
        "terms": [
            {"english": "Current Ratio", "hindi": "चालू अनुपात"},
            {"english": "Debt to Equity", "hindi": "ऋण से इक्विटी"},
            {"english": "Gross Margin", "hindi": "सकल मार्जिन"},
            {"english": "ROI", "hindi": "वापसी निवेश"}
        ]
    }

# File upload endpoint
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """Upload and process financial documents"""
    try:
        # Check file type
        allowed_extensions = ['.csv', '.xlsx', '.pdf']
        file_extension = os.path.splitext(file.filename)[1].lower()
        
        if file_extension not in allowed_extensions:
            return JSONResponse(
                status_code=400,
                content={"error": f"Unsupported file type. Allowed: {', '.join(allowed_extensions)}"}
            )
        
        # Create uploads directory if it doesn't exist
        upload_dir = "uploads"
        os.makedirs(upload_dir, exist_ok=True)
        
        # Read file content
        content = await file.read()
        
        # Save file
        file_path = os.path.join(upload_dir, file.filename)
        async with aiofiles.open(file_path, 'wb') as f:
            await f.write(content)
        
        # Analyze PDF content if it's a PDF
        analysis_result = {}
        if file_extension == '.pdf':
            extracted_text = extract_text_from_pdf(content)
            analysis_result = analyze_financial_text(extracted_text)
        
        # Process file (basic implementation)
        file_size = len(content)
        
        return {
            "message": "File uploaded successfully",
            "filename": file.filename,
            "size": file_size,
            "type": file_extension,
            "status": "completed",
            "analysis": analysis_result if file_extension == '.pdf' else None
        }
        
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": f"Upload failed: {str(e)}"}
        )

@app.get("/upload-status/{filename}")
async def get_upload_status(filename: str):
    """Get upload processing status"""
    file_path = os.path.join("uploads", filename)
    
    if os.path.exists(file_path):
        return {
            "filename": filename,
            "status": "completed",
            "message": "File processed successfully"
        }
    else:
        return JSONResponse(
            status_code=404,
            content={"error": "File not found"}
        )

@app.post("/generate/health-report")
async def generate_health_report():
    """Generate comprehensive financial health report"""
    try:
        report_data = {
            "report_id": f"HLTH_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "type": "Financial Health Report",
            "generated_at": datetime.now().isoformat(),
            "executive_summary": {
                "overall_health_score": "75/100 - Good",
                "key_strengths": "Strong liquidity and consistent profitability",
                "areas_for_improvement": "Cost management and revenue diversification",
                "outlook": "Positive with focused improvements"
            },
            "metrics": {
                "Health Score": 75,
                "Current Ratio": 2.5,
                "Profit Margin": "15.5%",
                "Cash Flow": "₹1,25,000",
                "Risk Level": "Medium",
                "Debt to Equity": 0.8,
                "Gross Margin": "35%",
                "Net Margin": "28%",
                "Operating Efficiency": "82%",
                "Liquidity Ratio": 1.8
            },
            "detailed_analysis": {
                "liquidity_analysis": {
                    "current_ratio": 2.5,
                    "interpretation": "Your current ratio of 2.5 indicates strong short-term financial health. You have ₹2.50 in current assets for every ₹1.00 of current liabilities.",
                    "benchmark": "Industry average is 1.5-2.0, so you're performing well above average.",
                    "recommendation": "Maintain this ratio but consider investing excess cash in growth opportunities."
                },
                "profitability_analysis": {
                    "gross_margin": "35%",
                    "net_margin": "28%",
                    "interpretation": "Your profit margins are healthy, indicating good pricing power and cost control.",
                    "benchmark": "Industry average is 20-25% gross margin, so you're outperforming peers.",
                    "recommendation": "Focus on maintaining margins while scaling operations."
                },
                "efficiency_analysis": {
                    "operating_efficiency": "82%",
                    "interpretation": "Your operating efficiency shows good utilization of resources.",
                    "benchmark": "Industry average is 70-75%, indicating strong operational management.",
                    "recommendation": "Continue optimizing processes to maintain this competitive advantage."
                }
            },
            "trend_analysis": {
                "revenue_trend": "Growing at 15% annually",
                "profit_trend": "Stable with slight improvement",
                "cash_flow_trend": "Positive and improving",
                "outlook": "Continued growth expected with proper capital management"
            },
            "risk_assessment": {
                "overall_risk": "Medium",
                "market_risk": "Low - Stable market position",
                "operational_risk": "Medium - Dependence on key personnel",
                "financial_risk": "Low - Strong liquidity",
                "mitigation_strategies": [
                    "Diversify customer base",
                    "Cross-train key personnel",
                    "Maintain cash reserves"
                ]
            },
            "recommendations": [
                "Optimize working capital management",
                "Review expense categories for cost reduction",
                "Consider diversifying revenue streams",
                "Invest in technology to improve efficiency",
                "Strengthen cash flow forecasting"
            ],
            "analysis": {
                "strengths": [
                    "Strong liquidity position with current ratio of 2.5",
                    "Consistent profitability with 28% net margin",
                    "Positive cash flow generation",
                    "Efficient asset utilization"
                ],
                "weaknesses": [
                    "High operational costs relative to revenue",
                    "Limited cash reserves for expansion",
                    "Dependence on single revenue stream",
                    "Seasonal business fluctuations"
                ],
                "opportunities": [
                    "Market expansion potential in adjacent segments",
                    "Digital transformation to reduce costs",
                    "Strategic partnerships for growth",
                    "Product line extension opportunities"
                ],
                "threats": [
                    "Increasing competition in core market",
                    "Regulatory changes affecting operations",
                    "Economic volatility impacting demand",
                    "Supply chain disruptions"
                ]
            }
        }
        
        # Generate PDF
        pdf_content = create_pdf_report(report_data, "health")
        
        return Response(
            content=pdf_content,
            media_type="application/pdf",
            headers={
                "Content-Disposition": f"attachment; filename={report_data['report_id']}.pdf"
            }
        )
        
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to generate report: {str(e)}"}
        )

@app.post("/generate/hindi-report")
async def generate_hindi_report():
    """Generate financial report in Hindi"""
    try:
        report_data = {
            "report_id": f"HI_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "type": "वित्तीय स्वास्थ्य रिपोर्ट",
            "generated_at": datetime.now().isoformat(),
            "executive_summary": {
                "overall_health_score": "75/100 - अच्छा",
                "key_strengths": "मजबूत तरलता और निरंतर लाभदायकता",
                "areas_for_improvement": "लागत प्रबंधन और राजस्व विविधता",
                "outlook": "केंद्रित सुधारों के साथ सकारात्मक"
            },
            "metrics": {
                "स्वास्थ्य स्कोर": 75,
                "चालू अनुपात": 2.5,
                "लाभ मार्जिन": "15.5%",
                "नकदी प्रवाह": "₹1,25,000",
                "जोखिम स्तर": "मध्यम",
                "ऋण से इक्विटी": 0.8,
                "सकल मार्जिन": "35%",
                "शुद्ध मार्जिन": "28%",
                "परिचालन दक्षता": "82%",
                "तरलता अनुपात": 1.8
            },
            "detailed_analysis": {
                "तरलता_विश्लेषण": {
                    "चालू_अनुपात": 2.5,
                    "व्याख्या": "आपका चालू अनुपात 2.5 मजबूत अल्पकालिक वित्तीय स्वास्थ्य का संकेत देता है। आपके पास प्रत्येक ₹1.00 की वर्तमान देयताओं के लिए ₹2.50 की वर्तमान संपत्ति है।",
                    "बेंचमार्क": "उद्योग औसत 1.5-2.0 है, इसलिए आप औसत से अच्छा प्रदर्शन कर रहे हैं।",
                    "सिफारिश": "इस अनुपात को बनाए रखें लेकिन विकास के अवसरों में अधिक नकदी का निवेश करने पर विचार करें।"
                },
                "लाभदायकता_विश्लेषण": {
                    "सकल_मार्जिन": "35%",
                    "शुद्ध_मार्जिन": "28%",
                    "व्याख्या": "आपका लाभ मार्जिन स्वस्थ है, जो अच्छी मूल्य निर्धारण शक्ति और लागत नियंत्रण का संकेत देता है।",
                    "बेंचमार्क": "उद्योग औसत 20-25% सकल मार्जिन है, इसलिए आप अपने प्रतिद्वंद्वियों से बेहतर प्रदर्शन कर रहे हैं।",
                    "सिफारिश": "संचालन को स्केल करते समय मार्जिन बनाए रखने पर ध्यान केंद्रित करें।"
                },
                "दक्षता_विश्लेषण": {
                    "परिचालन_दक्षता": "82%",
                    "व्याख्या": "आपकी परिचालन दक्षता संसाधनों के अच्छे उपयोग को दर्शाती है।",
                    "बेंचमार्क": "उद्योग औसत 70-75% है, जो मजबूत परिचालन प्रबंधन का संकेत देता है।",
                    "सिफारिश": "इस प्रतिस्पर्धात्मक लाभ को बनाए रखने के लिए प्रक्रियाओं को अनुकूलित करना जारी रखें।"
                }
            },
            "trend_analysis": {
                "राजस्व_प्रवृत्ति": "वार्षिक 15% की दर से बढ़ रहा है",
                "लाभ_प्रवृत्ति": "स्थिर और हल्के सुधार के साथ",
                "नकदी_प्रवाह_प्रवृत्ति": "सकारात्मक और सुधार कर रहा है",
                "दृष्टिकोण": "उचित पूंजी प्रबंधन के साथ निरंतर वृद्धि की उम्मीद"
            },
            "risk_assessment": {
                "समग्र_जोखिम": "मध्यम",
                "बाजार_जोखिम": "कम - स्थिर बाजार स्थिति",
                "परिचालन_जोखिम": "मध्यम - मुख्य कर्मियों पर निर्भरता",
                "वित्तीय_जोखिम": "कम - मजबूत तरलता",
                "शमन_रणनीतियां": [
                    "ग्राहक आधार को विविधतापूर्ण बनाएं",
                    "मुख्य कर्मियों को क्रॉस-ट्रेन करें",
                    "नकदी भंडार बनाए रखें"
                ]
            },
            "recommendations": [
                "कामकाजी पूंजी प्रबंधन को अनुकूलित करें",
                "लागत कम करने के लिए व्यय श्रेणियों की समीक्षा करें",
                "राजस्व धाराओं में विविधता लाने पर विचार करें",
                "दक्षता में सुधार के लिए प्रौद्योगिकी में निवेश करें",
                "नकदी प्रवाह पूर्वानुमान को मजबूत करें"
            ],
            "analysis": {
                "शक्तियां": [
                    "2.5 के चालू अनुपात के साथ मजबूत तरलता स्थिति",
                    "28% शुद्ध मार्जिन के साथ निरंतर लाभदायकता",
                    "सकारात्मक नकदी प्रवाह निर्माण",
                    "कुशल संपत्ति उपयोग"
                ],
                "कमजोरियां": [
                    "राजस्व के संबंध में उच्च परिचालन लागत",
                    "विस्तार के लिए सीमित नकदी भंडार",
                    "एकल राजस्व धारा पर निर्भरता",
                    "मौसमी व्यवसाय उतार-चढ़ाव"
                ],
                "अवसर": [
                    "आसन्न खंडों में बाजार विस्तार की क्षमता",
                    "लागत को कम करने के लिए डिजिटल परिवर्तन",
                    "विकास के लिए रणनीतिक साझेदारी",
                    "उत्पाद लाइन विस्तार अवसर"
                ],
                "खतरे": [
                    "मुख्य बाजार में बढ़ती प्रतिस्पर्धा",
                    "संचालन को प्रभावित करने वाले नियामी परिवर्तन",
                    "मांग को प्रभावित करने वाली आर्थिक अस्थिरता",
                    "आपूर्ति श्रृंखला विघटन"
                ]
            }
        }
        
        # Generate PDF
        pdf_content = create_pdf_report(report_data, "hindi")
        
        return Response(
            content=pdf_content,
            media_type="application/pdf",
            headers={
                "Content-Disposition": f"attachment; filename={report_data['report_id']}.pdf"
            }
        )
        
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": f"रिपोर्ट जेनरेट करने में विफल: {str(e)}"}
        )

@app.post("/generate/investor-report")
async def generate_investor_report():
    """Generate investor-ready financial report"""
    try:
        report_data = {
            "report_id": f"INV_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "type": "Investor Report",
            "generated_at": datetime.now().isoformat(),
            "executive_summary": {
                "revenue_growth": "25% YoY",
                "profitability": "Strong",
                "market_position": "Competitive",
                "investment_opportunity": "High Potential",
                "key_highlights": "Consistent growth with strong margins"
            },
            "financial_highlights": {
                "annual_revenue": "₹1.8M",
                "ebitda": "₹450K",
                "net_profit": "₹280K",
                "roi": "18.2%",
                "break_even_point": "Q2 2023",
                "gross_margin": "35%",
                "operating_margin": "25%",
                "net_margin": "15.6%"
            },
            "detailed_financials": {
                "revenue_analysis": {
                    "total_revenue": "₹1,800,000",
                    "revenue_growth": "25% year-over-year",
                    "revenue_breakdown": {
                        "primary_business": "75%",
                        "secondary_services": "20%",
                        "other_income": "5%"
                    },
                    "interpretation": "Strong revenue growth indicates market acceptance and business scalability. The 25% YoY growth significantly outperforms industry average of 12-15%.",
                    "outlook": "Projected 30% growth for next fiscal year based on pipeline and market expansion."
                },
                "profitability_analysis": {
                    "gross_profit": "₹630,000 (35% margin)",
                    "operating_profit": "₹450,000 (25% margin)",
                    "net_profit": "₹280,000 (15.6% margin)",
                    "interpretation": "Healthy profit margins demonstrate strong pricing power and operational efficiency. Net margin of 15.6% is above industry average of 10-12%.",
                    "key_drivers": "Premium pricing strategy, efficient cost management, economies of scale"
                },
                "cash_flow_analysis": {
                    "operating_cash_flow": "₹320,000",
                    "investing_cash_flow": "-₹80,000",
                    "financing_cash_flow": "₹40,000",
                    "net_cash_flow": "₹280,000",
                    "interpretation": "Strong operating cash flow generation indicates healthy business operations. Positive net cash flow provides financial flexibility.",
                    "cash_conversion_cycle": "45 days (improving from 60 days last year)"
                }
            },
            "key_metrics": {
                "customer_acquisition_cost": "₹2,500",
                "lifetime_value": "₹25,000",
                "churn_rate": "8%",
                "monthly_active_users": "12,500",
                "average_revenue_per_user": "₹12,000",
                "customer_satisfaction_score": "4.6/5.0",
                "interpretation": "Strong LTV:CAC ratio of 10:1 indicates healthy unit economics. Low churn rate demonstrates customer satisfaction and product-market fit."
            },
            "market_analysis": {
                "total_addressable_market": "₹50B",
                "serviceable_addressable_market": "₹15B",
                "serviceable_obtainable_market": "₹3B",
                "current_market_share": "0.06%",
                "growth_potential": "Significant opportunity for market expansion",
                "competitive_position": "Strong differentiation with technology advantage"
            },
            "growth_drivers": {
                "primary_drivers": [
                    "Product innovation and feature enhancement",
                    "Geographic expansion into new markets",
                    "Strategic partnerships and alliances"
                ],
                "secondary_drivers": [
                    "Digital marketing optimization",
                    "Customer retention programs",
                    "Operational efficiency improvements"
                ]
            },
            "risk_factors": {
                "market_risks": [
                    "Intense competition in core segments",
                    "Regulatory changes affecting operations",
                    "Economic volatility impacting customer spending"
                ],
                "operational_risks": [
                    "Key person dependency",
                    "Technology infrastructure scalability",
                    "Supply chain disruptions"
                ],
                "financial_risks": [
                    "Working capital requirements for growth",
                    "Currency exchange rate fluctuations",
                    "Interest rate sensitivity"
                ],
                "mitigation_strategies": [
                    "Diversification of revenue streams",
                    "Strong corporate governance practices",
                    "Comprehensive insurance coverage",
                    "Regular stress testing of financial models"
                ]
            },
            "investment_highlights": {
                "funding_required": "₹50M for Series B",
                "use_of_proceeds": {
                    "product_development": "40%",
                    "market_expansion": "30%",
                    "working_capital": "20%",
                    "strategic_acquisitions": "10%"
                },
                "projected_roi": "3.5x within 5 years",
                "exit_opportunities": [
                    "IPO in 3-4 years",
                    "Strategic acquisition by major player",
                    "Secondary market sale"
                ]
            },
            "recommendations": [
                "Consider strategic investment for market expansion",
                "Focus on scaling operations while maintaining margins",
                "Invest in technology to strengthen competitive advantage",
                "Develop strategic partnerships for growth",
                "Maintain strong corporate governance practices"
            ],
            "analysis": {
                "strengths": [
                    "Strong revenue growth trajectory (25% YoY)",
                    "Healthy profit margins above industry average",
                    "Positive cash flow generation",
                    "Strong unit economics with LTV:CAC of 10:1",
                    "Experienced management team",
                    "Proprietary technology platform"
                ],
                "weaknesses": [
                    "Limited market share in large addressable market",
                    "Dependency on key personnel",
                    "Concentration risk in customer base",
                    "Limited geographic diversification"
                ],
                "opportunities": [
                    "Large untapped market segments",
                    "Digital transformation trends accelerating adoption",
                    "Potential for strategic acquisitions",
                    "International expansion opportunities",
                    "Product line extensions"
                ],
                "threats": [
                    "Increasing competition from established players",
                    "Rapid technological changes requiring continuous innovation",
                    "Regulatory compliance costs increasing",
                    "Economic uncertainty affecting customer spending"
                ]
            }
        }
        
        # Generate PDF
        pdf_content = create_pdf_report(report_data, "investor")
        
        return Response(
            content=pdf_content,
            media_type="application/pdf",
            headers={
                "Content-Disposition": f"attachment; filename={report_data['report_id']}.pdf"
            }
        )
        
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to generate report: {str(e)}"}
        )

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)