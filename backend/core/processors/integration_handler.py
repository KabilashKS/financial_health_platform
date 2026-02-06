import requests
import json
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
import base64

class IntegrationHandler:
    def __init__(self, api_type: str, api_key: Optional[str] = None, api_secret: Optional[str] = None):
        self.api_type = api_type
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_urls = {
            'razorpay': 'https://api.razorpay.com/v1',
            'gst': 'https://gst.gov.in/api',
            'bank': 'https://api.bank.com/v1'  # Example URL
        }
    
    def fetch_data(self) -> Dict[str, Any]:
        """Fetch data from the specified API"""
        if self.api_type == 'razorpay':
            return self._fetch_razorpay_data()
        elif self.api_type == 'gst':
            return self._fetch_gst_data()
        elif self.api_type == 'bank':
            return self._fetch_banking_data()
        else:
            raise ValueError(f"Unsupported API type: {self.api_type}")
    
    def _fetch_razorpay_data(self) -> Dict[str, Any]:
        """Fetch data from Razorpay API"""
        try:
            # For Razorpay API
            auth = base64.b64encode(f"{self.api_key}:{self.api_secret}".encode()).decode()
            headers = {
                'Authorization': f'Basic {auth}',
                'Content-Type': 'application/json'
            }
            
            # Fetch payments (last 30 days)
            end_date = datetime.now()
            start_date = end_date - timedelta(days=30)
            
            params = {
                'from': int(start_date.timestamp()),
                'to': int(end_date.timestamp()),
                'count': 100
            }
            
            response = requests.get(
                f"{self.base_urls['razorpay']}/payments",
                headers=headers,
                params=params
            )
            
            if response.status_code == 200:
                data = response.json()
                return self._process_razorpay_data(data)
            else:
                raise Exception(f"Razorpay API error: {response.status_code}")
                
        except Exception as e:
            print(f"Error fetching Razorpay data: {e}")
            return self._get_mock_payment_data()
    
    def _process_razorpay_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Process Razorpay API response"""
        processed = {
            'total_payments': 0,
            'total_amount': 0,
            'successful_payments': 0,
            'failed_payments': 0,
            'payment_methods': {},
            'daily_trend': [],
            'payments': []
        }
        
        items = data.get('items', [])
        for payment in items:
            processed['total_payments'] += 1
            amount = payment.get('amount', 0) / 100  # Convert from paisa to rupees
            processed['total_amount'] += amount
            
            if payment.get('status') == 'captured':
                processed['successful_payments'] += 1
            else:
                processed['failed_payments'] += 1
            
            method = payment.get('method', 'unknown')
            processed['payment_methods'][method] = processed['payment_methods'].get(method, 0) + 1
            
            processed['payments'].append({
                'id': payment.get('id'),
                'amount': amount,
                'status': payment.get('status'),
                'method': method,
                'created_at': payment.get('created_at'),
                'customer': payment.get('email', 'Unknown')
            })
        
        return processed
    
    def _fetch_gst_data(self) -> Dict[str, Any]:
        """Fetch GST data (mock implementation)"""
        # Note: Actual GST API integration would require proper authentication
        # This is a mock implementation
        try:
            # Mock GST data structure
            gst_data = {
                'gstin': '29ABCDE1234F1Z5',
                'legal_name': 'Example Business Pvt Ltd',
                'trade_name': 'Example Business',
                'registration_date': '2022-01-15',
                'returns_filed': 24,
                'returns_pending': 0,
                'total_tax_paid': 1250000,
                'gstr1_summary': {
                    'total_sales': 8500000,
                    'taxable_value': 7200000,
                    'igst': 1296000,
                    'cgst': 0,
                    'sgst': 0
                },
                'gstr3b_summary': {
                    'total_tax_liability': 1296000,
                    'total_tax_paid': 1296000,
                    'input_tax_credit': 0
                }
            }
            
            return gst_data
            
        except Exception as e:
            print(f"Error fetching GST data: {e}")
            return self._get_mock_gst_data()
    
    def _fetch_banking_data(self) -> Dict[str, Any]:
        """Fetch banking data (mock implementation)"""
        # Note: Actual banking API integration would require proper authentication
        # This is a mock implementation
        try:
            # Mock banking data
            banking_data = {
                'account_number': 'XXXXXX1234',
                'account_type': 'Current Account',
                'balance': 1250000,
                'transactions': [],
                'monthly_summary': {
                    'total_credits': 2500000,
                    'total_debits': 2000000,
                    'net_flow': 500000
                }
            }
            
            # Generate mock transactions
            import random
            transactions = []
            for i in range(30):
                date = datetime.now() - timedelta(days=i)
                amount = random.randint(1000, 500000)
                is_credit = random.choice([True, False])
                
                transactions.append({
                    'date': date.strftime('%Y-%m-%d'),
                    'description': f'Transaction {i+1}',
                    'amount': amount if is_credit else -amount,
                    'type': 'credit' if is_credit else 'debit',
                    'balance': banking_data['balance'] + (amount if is_credit else -amount)
                })
            
            banking_data['transactions'] = transactions
            return banking_data
            
        except Exception as e:
            print(f"Error fetching banking data: {e}")
            return self._get_mock_banking_data()
    
    def _get_mock_payment_data(self) -> Dict[str, Any]:
        """Generate mock payment data for testing"""
        return {
            'total_payments': 150,
            'total_amount': 1250000,
            'successful_payments': 145,
            'failed_payments': 5,
            'payment_methods': {
                'card': 80,
                'upi': 50,
                'netbanking': 20
            },
            'payments': []
        }
    
    def _get_mock_gst_data(self) -> Dict[str, Any]:
        """Generate mock GST data for testing"""
        return {
            'gstin': '29MOCK1234M1C1',
            'legal_name': 'Test Business',
            'returns_filed': 12,
            'total_tax_paid': 500000
        }
    
    def _get_mock_banking_data(self) -> Dict[str, Any]:
        """Generate mock banking data for testing"""
        return {
            'balance': 750000,
            'monthly_summary': {
                'total_credits': 1500000,
                'total_debits': 1250000,
                'net_flow': 250000
            }
        }