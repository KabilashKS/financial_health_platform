from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta

class ComplianceChecker:
    def __init__(self, financial_data: Dict[str, Any], business_type: str = "private"):
        self.data = financial_data
        self.business_type = business_type
        self.compliance_issues = []
        
    def check_all_compliance(self) -> Dict[str, Any]:
        """Check all compliance requirements"""
        compliance = {}
        
        compliance['tax_compliance'] = self.check_tax_compliance()
        compliance['gst_compliance'] = self.check_gst_compliance()
        compliance['statutory_compliance'] = self.check_statutory_compliance()
        compliance['financial_reporting'] = self.check_financial_reporting()
        compliance['industry_specific'] = self.check_industry_specific_compliance()
        
        # Overall compliance status
        all_issues = []
        for category, result in compliance.items():
            if 'issues' in result:
                all_issues.extend(result['issues'])
        
        compliance['overall_status'] = 'Compliant' if not all_issues else 'Non-Compliant'
        compliance['total_issues'] = len(all_issues)
        compliance['critical_issues'] = len([i for i in all_issues if i.get('severity') == 'critical'])
        
        self.compliance_issues = all_issues
        return compliance
    
    def check_tax_compliance(self) -> Dict[str, Any]:
        """Check tax compliance"""
        issues = []
        
        # Check if tax payments are up to date
        tax_paid = self.data.get('tax_paid', 0)
        tax_liability = self.data.get('tax_liability', 0)
        
        if tax_liability > tax_paid:
            issues.append({
                'code': 'TAX-001',
                'description': f'Tax arrears: ₹{tax_liability - tax_paid:,.2f}',
                'severity': 'critical',
                'deadline': 'Immediate',
                'action': 'Pay outstanding tax liability'
            })
        
        # Check advance tax payments (for businesses above threshold)
        revenue = self.data.get('revenue', 0)
        if revenue > 10000000:  # 1 crore threshold
            advance_tax_paid = self.data.get('advance_tax_paid', 0)
            estimated_tax = revenue * 0.3  # Rough estimate
            
            if advance_tax_paid < estimated_tax * 0.9:
                issues.append({
                    'code': 'TAX-002',
                    'description': 'Insufficient advance tax payments',
                    'severity': 'high',
                    'deadline': 'Quarterly',
                    'action': 'Increase advance tax payments to avoid interest penalties'
                })
        
        # TDS compliance
        tds_deducted = self.data.get('tds_deducted', 0)
        tds_payable = self.data.get('tds_payable', 0)
        
        if tds_payable > tds_deducted:
            issues.append({
                'code': 'TAX-003',
                'description': f'TDS short deduction: ₹{tds_payable - tds_deducted:,.2f}',
                'severity': 'high',
                'deadline': 'Monthly',
                'action': 'Deduct and deposit TDS as per applicable rates'
            })
        
        return {
            'status': 'Compliant' if not issues else 'Non-Compliant',
            'issues': issues,
            'checks_performed': len(issues) + 3
        }
    
    def check_gst_compliance(self) -> Dict[str, Any]:
        """Check GST compliance"""
        issues = []
        
        # Check GST registration
        gstin = self.data.get('gstin')
        if not gstin:
            issues.append({
                'code': 'GST-001',
                'description': 'GST registration not found',
                'severity': 'critical',
                'deadline': 'Immediate',
                'action': 'Register for GST if turnover exceeds ₹20 lakhs (₹10 lakhs for special category states)'
            })
        
        # Check GST return filings
        gstr_filed = self.data.get('gstr_filed', 0)
        gstr_due = self.data.get('gstr_due', 0)
        
        if gstr_due > gstr_filed:
            issues.append({
                'code': 'GST-002',
                'description': f'Pending GST returns: {gstr_due - gstr_filed}',
                'severity': 'critical',
                'deadline': 'Monthly/Quarterly',
                'action': 'File pending GST returns immediately to avoid penalties'
            })
        
        # Check input tax credit reconciliation
        itc_claimed = self.data.get('itc_claimed', 0)
        itc_available = self.data.get('itc_available', 0)
        
        if abs(itc_claimed - itc_available) > itc_available * 0.1:  # 10% tolerance
            issues.append({
                'code': 'GST-003',
                'description': 'Input tax credit mismatch',
                'severity': 'high',
                'deadline': 'Monthly',
                'action': 'Reconcile GSTR-2A/2B with books of accounts'
            })
        
        # Check GST payments
        gst_paid = self.data.get('gst_paid', 0)
        gst_liability = self.data.get('gst_liability', 0)
        
        if gst_liability > gst_paid:
            issues.append({
                'code': 'GST-004',
                'description': f'Outstanding GST payment: ₹{gst_liability - gst_paid:,.2f}',
                'severity': 'critical',
                'deadline': 'Monthly',
                'action': 'Pay outstanding GST with interest if applicable'
            })
        
        return {
            'status': 'Compliant' if not issues else 'Non-Compliant',
            'issues': issues,
            'checks_performed': len(issues) + 4
        }
    
    def check_statutory_compliance(self) -> Dict[str, Any]:
        """Check statutory compliance"""
        issues = []
        
        # Check for company registration (if applicable)
        if self.business_type in ['private', 'public']:
            registration = self.data.get('company_registration')
            if not registration:
                issues.append({
                    'code': 'STAT-001',
                    'description': 'Company registration not found',
                    'severity': 'critical',
                    'deadline': 'N/A',
                    'action': 'Complete company registration with ROC'
                })
        
        # Check for professional tax registration
        pt_registration = self.data.get('professional_tax_registration')
        if not pt_registration:
            issues.append({
                'code': 'STAT-002',
                'description': 'Professional tax registration may be required',
                'severity': 'medium',
                'deadline': 'State-specific',
                'action': 'Check state requirements for professional tax registration'
            })
        
        # Check for shop & establishment registration
        if self.data.get('has_physical_premises', False):
            shop_registration = self.data.get('shop_establishment_registration')
            if not shop_registration:
                issues.append({
                    'code': 'STAT-003',
                    'description': 'Shop & Establishment registration required',
                    'severity': 'high',
                    'deadline': 'Within 30 days of commencement',
                    'action': 'Register under Shops & Establishment Act'
                })
        
        # Check for PF/ESI registration (if employees > threshold)
        employee_count = self.data.get('employee_count', 0)
        if employee_count >= 20:  # PF threshold
            pf_registration = self.data.get('pf_registration')
            if not pf_registration:
                issues.append({
                    'code': 'STAT-004',
                    'description': 'PF registration required (20+ employees)',
                    'severity': 'high',
                    'deadline': 'Immediate',
                    'action': 'Register for Employees Provident Fund'
                })
        
        if employee_count >= 10:  # ESI threshold (varies by state)
            esi_registration = self.data.get('esi_registration')
            if not esi_registration:
                issues.append({
                    'code': 'STAT-005',
                    'description': 'ESI registration may be required (10+ employees)',
                    'severity': 'medium',
                    'deadline': 'State-specific',
                    'action': 'Check ESI applicability and register if required'
                })
        
        return {
            'status': 'Compliant' if not issues else 'Non-Compliant',
            'issues': issues,
            'checks_performed': len(issues) + 5
        }
    
    def check_financial_reporting(self) -> Dict[str, Any]:
        """Check financial reporting compliance"""
        issues = []
        
        # Check for audited financial statements
        if self.business_type in ['private', 'public']:
            audited_fs = self.data.get('audited_financial_statements', False)
            if not audited_fs:
                issues.append({
                    'code': 'FR-001',
                    'description': 'Statutory audit required',
                    'severity': 'high',
                    'deadline': 'Within 6 months of FY end',
                    'action': 'Get financial statements audited by CA'
                })
        
        # Check for tax audit (if turnover > ₹1 crore)
        revenue = self.data.get('revenue', 0)
        if revenue > 10000000:  # 1 crore threshold
            tax_audit = self.data.get('tax_audit_done', False)
            if not tax_audit:
                issues.append({
                    'code': 'FR-002',
                    'description': 'Tax audit required (turnover > ₹1 crore)',
                    'severity': 'critical',
                    'deadline': '30th September',
                    'action': 'Complete tax audit under Section 44AB'
                })
        
        # Check for balance sheet filing with ROC (for companies)
        if self.business_type in ['private', 'public']:
            roc_filing = self.data.get('roc_filing_done', False)
            if not roc_filing:
                issues.append({
                    'code': 'FR-003',
                    'description': 'ROC filing pending',
                    'severity': 'high',
                    'deadline': 'Within 30 days of AGM',
                    'action': 'File AOC-4 and MGT-7 with ROC'
                })
        
        # Check for director's report
        if self.business_type in ['private', 'public']:
            directors_report = self.data.get('directors_report_prepared', False)
            if not directors_report:
                issues.append({
                    'code': 'FR-004',
                    'description': "Director's report not prepared",
                    'severity': 'medium',
                    'deadline': 'Before AGM',
                    'action': "Prepare and include director's report with financial statements"
                })
        
        return {
            'status': 'Compliant' if not issues else 'Non-Compliant',
            'issues': issues,
            'checks_performed': len(issues) + 4
        }
    
    def check_industry_specific_compliance(self) -> Dict[str, Any]:
        """Check industry-specific compliance requirements"""
        issues = []
        industry = self.data.get('industry', 'general').lower()
        
        if industry == 'manufacturing':
            # Factory license
            factory_license = self.data.get('factory_license')
            if not factory_license:
                issues.append({
                    'code': 'IND-001',
                    'description': 'Factory license required',
                    'severity': 'critical',
                    'deadline': 'Before commencement',
                    'action': 'Obtain factory license from state authorities'
                })
            
            # Pollution control board consent
            pollution_consent = self.data.get('pollution_consent')
            if not pollution_consent:
                issues.append({
                    'code': 'IND-002',
                    'description': 'Pollution control board consent required',
                    'severity': 'critical',
                    'deadline': 'Before commencement',
                    'action': 'Obtain consent from State Pollution Control Board'
                })
        
        elif industry == 'food':
            # FSSAI license
            fssai_license = self.data.get('fssai_license')
            if not fssai_license:
                issues.append({
                    'code': 'IND-003',
                    'description': 'FSSAI license required',
                    'severity': 'critical',
                    'deadline': 'Before commencement',
                    'action': 'Obtain FSSAI license/registration'
                })
        
        elif industry == 'healthcare':
            # Clinical establishment registration
            clinical_registration = self.data.get('clinical_registration')
            if not clinical_registration:
                issues.append({
                    'code': 'IND-004',
                    'description': 'Clinical establishment registration required',
                    'severity': 'critical',
                    'deadline': 'Before commencement',
                    'action': 'Register under Clinical Establishments Act'
                })
        
        elif industry == 'transport':
            # Road transport permit
            transport_permit = self.data.get('transport_permit')
            if not transport_permit:
                issues.append({
                    'code': 'IND-005',
                    'description': 'Road transport permit required',
                    'severity': 'critical',
                    'deadline': 'Before operations',
                    'action': 'Obtain national/state permit for transport vehicles'
                })
        
        return {
            'status': 'Compliant' if not issues else 'Non-Compliant',
            'issues': issues,
            'checks_performed': len(issues)
        }
    
    def generate_compliance_calendar(self) -> List[Dict[str, Any]]:
        """Generate compliance calendar for next 12 months"""
        calendar = []
        today = datetime.now()
        
        # Monthly compliances
        for month in range(12):
            month_date = today + timedelta(days=30 * month)
            
            # GST return (monthly/quarterly)
            if month % 3 == 0:  # Quarterly
                calendar.append({
                    'compliance': 'GSTR-3B Filing',
                    'due_date': month_date.replace(day=20).strftime('%Y-%m-%d'),
                    'frequency': 'Monthly',
                    'authority': 'GST',
                    'penalty': '₹50 per day (₹20 for nil return)'
                })
            
            # TDS payment
            calendar.append({
                'compliance': 'TDS Payment',
                'due_date': month_date.replace(day=7).strftime('%Y-%m-%d'),
                'frequency': 'Monthly',
                'authority': 'Income Tax',
                'penalty': '1.5% per month interest'
            })
        
        # Quarterly compliances
        quarters = [3, 6, 9, 12]
        for quarter in quarters:
            quarter_date = today + timedelta(days=90 * (quarter // 3))
            
            # Advance tax
            calendar.append({
                'compliance': 'Advance Tax Payment',
                'due_date': quarter_date.replace(day=15).strftime('%Y-%m-%d'),
                'frequency': 'Quarterly',
                'authority': 'Income Tax',
                'penalty': '1% per month interest'
            })
        
        # Annual compliances
        if self.business_type in ['private', 'public']:
            # ROC filing
            calendar.append({
                'compliance': 'ROC Annual Filing',
                'due_date': today.replace(month=10, day=30).strftime('%Y-%m-%d'),
                'frequency': 'Annual',
                'authority': 'ROC',
                'penalty': '₹100 per day'
            })
            
            # Tax audit
            calendar.append({
                'compliance': 'Tax Audit Report',
                'due_date': today.replace(month=9, day=30).strftime('%Y-%m-%d'),
                'frequency': 'Annual',
                'authority': 'Income Tax',
                'penalty': '0.5% of turnover or ₹1,50,000'
            })
        
        # Sort by due date
        calendar.sort(key=lambda x: x['due_date'])
        
        return calendar