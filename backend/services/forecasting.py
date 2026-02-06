import pandas as pd
import numpy as np
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
import warnings
warnings.filterwarnings('ignore')

class FinancialForecaster:
    def __init__(self, financial_data: Dict[str, Any]):
        self.data = financial_data
        self.forecasts = {}
        
    def generate_forecast(self, periods: int = 12, forecast_type: str = "revenue") -> Dict[str, Any]:
        """Generate financial forecasts"""
        if forecast_type == "revenue":
            return self._forecast_revenue(periods)
        elif forecast_type == "profit":
            return self._forecast_profit(periods)
        elif forecast_type == "cash_flow":
            return self._forecast_cash_flow(periods)
        elif forecast_type == "balance_sheet":
            return self._forecast_balance_sheet(periods)
        else:
            raise ValueError(f"Unsupported forecast type: {forecast_type}")
    
    def _forecast_revenue(self, periods: int) -> Dict[str, Any]:
        """Forecast revenue using multiple methods"""
        # Get historical revenue data
        historical = self._get_historical_data('revenue')
        
        if len(historical) < 3:
            # Not enough data, use simple growth rate
            return self._simple_growth_forecast(historical, periods, 'revenue')
        
        # Try different forecasting methods
        forecasts = {}
        
        # Method 1: Linear regression
        linear_forecast = self._linear_regression_forecast(historical, periods)
        forecasts['linear'] = linear_forecast
        
        # Method 2: Moving average
        ma_forecast = self._moving_average_forecast(historical, periods)
        forecasts['moving_average'] = ma_forecast
        
        # Method 3: Seasonal decomposition (if enough data)
        if len(historical) >= 12:
            seasonal_forecast = self._seasonal_forecast(historical, periods)
            forecasts['seasonal'] = seasonal_forecast
        
        # Combine forecasts (weighted average)
        combined = self._combine_forecasts(forecasts)
        
        return {
            'periods': periods,
            'historical': historical,
            'forecast': combined,
            'methods': forecasts,
            'confidence_interval': self._calculate_confidence_interval(historical, combined)
        }
    
    def _forecast_profit(self, periods: int) -> Dict[str, Any]:
        """Forecast profit based on revenue and margins"""
        revenue_forecast = self._forecast_revenue(periods)['forecast']
        
        # Get historical profit margins
        historical_margins = self._get_historical_data('profit_margin')
        
        if len(historical_margins) == 0:
            # Use average margin from current data
            current_margin = self.data.get('net_margin', 10) / 100  # Default 10%
            forecast_margins = [current_margin] * periods
        else:
            # Forecast margins
            forecast_margins = self._moving_average_forecast(historical_margins, periods)
        
        # Calculate profit forecast
        profit_forecast = []
        for i in range(periods):
            revenue = revenue_forecast[i]
            margin = forecast_margins[i] if i < len(forecast_margins) else forecast_margins[-1]
            profit = revenue * margin
            profit_forecast.append(profit)
        
        return {
            'periods': periods,
            'revenue_forecast': revenue_forecast,
            'margin_forecast': forecast_margins,
            'profit_forecast': profit_forecast,
            'historical_profit': self._get_historical_data('net_income')
        }
    
    def _forecast_cash_flow(self, periods: int) -> Dict[str, Any]:
        """Forecast cash flow components"""
        revenue_forecast = self._forecast_revenue(periods)['forecast']
        
        # Calculate operating cash flow (typically 70-90% of net income)
        profit_forecast = self._forecast_profit(periods)['profit_forecast']
        
        operating_cash_forecast = []
        investing_cash_forecast = []
        financing_cash_forecast = []
        
        for i in range(periods):
            # Operating cash flow (profit adjusted for non-cash items)
            profit = profit_forecast[i]
            operating_cash = profit * 0.8  # Assume 80% conversion
            
            # Investing cash flow (negative for capex)
            capex_ratio = 0.15  # 15% of revenue for capex
            investing_cash = -revenue_forecast[i] * capex_ratio
            
            # Financing cash flow (assume stable)
            financing_cash = 0
            
            operating_cash_forecast.append(operating_cash)
            investing_cash_forecast.append(investing_cash)
            financing_cash_forecast.append(financing_cash)
        
        # Calculate net cash flow
        net_cash_forecast = []
        for i in range(periods):
            net_cash = (
                operating_cash_forecast[i] +
                investing_cash_forecast[i] +
                financing_cash_forecast[i]
            )
            net_cash_forecast.append(net_cash)
        
        return {
            'periods': periods,
            'operating_cash_flow': operating_cash_forecast,
            'investing_cash_flow': investing_cash_forecast,
            'financing_cash_flow': financing_cash_forecast,
            'net_cash_flow': net_cash_forecast
        }
    
    def _get_historical_data(self, metric: str) -> List[float]:
        """Get historical data for a metric"""
        # In production, this would fetch from database
        # For now, generate mock historical data
        
        if metric == 'revenue':
            current = self.data.get('revenue', 1000000)
            # Generate 12 months of historical data with trend
            historical = []
            for i in range(12, 0, -1):
                month_revenue = current * (0.95 ** i)  # 5% monthly growth
                historical.append(month_revenue * (0.9 + 0.2 * np.random.random()))  # Add noise
            return historical[::-1]  # Return in chronological order
        
        elif metric == 'profit_margin':
            current = self.data.get('net_margin', 10) / 100
            historical = [current * (0.95 + 0.1 * np.random.random()) for _ in range(12)]
            return historical
        
        elif metric == 'net_income':
            revenue = self.data.get('revenue', 1000000)
            margin = self.data.get('net_margin', 10) / 100
            current = revenue * margin
            historical = [current * (0.9 + 0.2 * np.random.random()) for _ in range(12)]
            return historical
        
        return []
    
    def _simple_growth_forecast(self, historical: List[float], periods: int, metric: str) -> Dict[str, Any]:
        """Simple growth rate based forecast"""
        if len(historical) < 2:
            # Not enough data, use current value
            current = self.data.get(metric, 1000000)
            growth_rate = 0.05  # 5% default growth
        else:
            # Calculate growth rate
            current = historical[-1]
            if historical[0] > 0:
                total_growth = (historical[-1] - historical[0]) / historical[0]
                growth_rate = total_growth / len(historical)
            else:
                growth_rate = 0.05
        
        # Generate forecast
        forecast = []
        for i in range(1, periods + 1):
            value = current * ((1 + growth_rate) ** i)
            forecast.append(value)
        
        return {
            'periods': periods,
            'forecast': forecast,
            'growth_rate': growth_rate,
            'method': 'simple_growth'
        }
    
    def _linear_regression_forecast(self, historical: List[float], periods: int) -> List[float]:
        """Linear regression forecast"""
        X = np.array(range(len(historical))).reshape(-1, 1)
        y = np.array(historical)
        
        model = LinearRegression()
        model.fit(X, y)
        
        # Forecast future periods
        X_future = np.array(range(len(historical), len(historical) + periods)).reshape(-1, 1)
        forecast = model.predict(X_future)
        
        return forecast.tolist()
    
    def _moving_average_forecast(self, historical: List[float], periods: int, window: int = 3) -> List[float]:
        """Moving average forecast"""
        forecast = []
        for i in range(periods):
            # Use last 'window' values for average
            if len(historical) >= window:
                avg = np.mean(historical[-window:])
            else:
                avg = np.mean(historical) if historical else historical[-1] if historical else 0
            
            forecast.append(avg)
            # Update historical for next iteration (simulating recursive forecast)
            historical.append(avg)
        
        return forecast[:periods]  # Return only the requested periods
    
    def _seasonal_forecast(self, historical: List[float], periods: int) -> List[float]:
        """Simple seasonal forecast (monthly patterns)"""
        if len(historical) < 12:
            return self._moving_average_forecast(historical, periods)
        
        # Calculate monthly indices
        monthly_data = {}
        for i, value in enumerate(historical):
            month = i % 12
            if month not in monthly_data:
                monthly_data[month] = []
            monthly_data[month].append(value)
        
        # Calculate average for each month
        monthly_avg = {}
        for month in monthly_data:
            monthly_avg[month] = np.mean(monthly_data[month])
        
        # Calculate overall average
        overall_avg = np.mean(list(monthly_avg.values()))
        
        # Calculate seasonal indices
        seasonal_indices = {}
        for month in monthly_avg:
            seasonal_indices[month] = monthly_avg[month] / overall_avg
        
        # Generate forecast
        forecast = []
        trend = self._linear_regression_forecast(historical, 1)[0] / historical[-1] if historical[-1] > 0 else 1
        
        for i in range(periods):
            month = (len(historical) + i) % 12
            seasonal_factor = seasonal_indices.get(month, 1)
            
            if i == 0:
                base = historical[-1]
            else:
                base = forecast[-1]
            
            next_value = base * trend * seasonal_factor
            forecast.append(next_value)
        
        return forecast
    
    def _combine_forecasts(self, forecasts: Dict[str, List[float]]) -> List[float]:
        """Combine multiple forecasts using weighted average"""
        if not forecasts:
            return []
        
        # Different weights for different methods
        weights = {
            'linear': 0.4,
            'moving_average': 0.3,
            'seasonal': 0.3
        }
        
        # Get the forecast with most periods as reference length
        max_periods = max(len(f) for f in forecasts.values())
        
        combined = []
        for i in range(max_periods):
            weighted_sum = 0
            total_weight = 0
            
            for method, values in forecasts.items():
                if i < len(values):
                    weight = weights.get(method, 0.1)
                    weighted_sum += values[i] * weight
                    total_weight += weight
            
            if total_weight > 0:
                combined.append(weighted_sum / total_weight)
            else:
                combined.append(0)
        
        return combined
    
    def _calculate_confidence_interval(self, historical: List[float], forecast: List[float]) -> Dict[str, List[float]]:
        """Calculate confidence intervals for forecast"""
        if len(historical) < 2:
            return {'lower': forecast, 'upper': forecast}
        
        # Calculate historical volatility
        returns = []
        for i in range(1, len(historical)):
            if historical[i-1] > 0:
                returns.append((historical[i] - historical[i-1]) / historical[i-1])
        
        if not returns:
            return {'lower': forecast, 'upper': forecast}
        
        volatility = np.std(returns)
        
        # Calculate confidence intervals (95% confidence)
        lower_bound = []
        upper_bound = []
        
        for i, value in enumerate(forecast):
            z_score = 1.96  # 95% confidence
            margin = value * volatility * z_score * np.sqrt(i + 1)
            
            lower_bound.append(max(0, value - margin))
            upper_bound.append(value + margin)
        
        return {
            'lower': lower_bound,
            'upper': upper_bound
        }
    
    def get_confidence_interval(self) -> Dict[str, Any]:
        """Get confidence interval for the latest forecast"""
        if not self.forecasts:
            return {}
        
        # This would return the confidence interval from the latest forecast
        return self.forecasts.get('confidence_interval', {})