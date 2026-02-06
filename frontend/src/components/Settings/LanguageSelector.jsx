import React, { useState, useEffect } from 'react';
import { 
  Grid, Paper, Typography, Box, Card, CardContent,
  LinearProgress, Alert, Button, Chip
} from '@mui/material';
import {
  TrendingUp,
  TrendingDown,
  AccountBalance,
  AttachMoney,
  Warning,
  CheckCircle
} from '@mui/icons-material';
import { LineChart, Line, BarChart, Bar, PieChart, Pie, Cell } from 'recharts';
import './Dashboard.css';

const Dashboard = ({ businessData }) => {
  const [healthScore, setHealthScore] = useState(0);
  const [keyMetrics, setKeyMetrics] = useState({});
  const [alerts, setAlerts] = useState([]);
  const [chartData, setChartData] = useState([]);

  useEffect(() => {
    // Fetch dashboard data
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      const response = await fetch('/api/v1/analysis/dashboard');
      const data = await response.json();
      setHealthScore(data.health_score);
      setKeyMetrics(data.key_metrics);
      setAlerts(data.alerts);
      setChartData(data.chart_data);
    } catch (error) {
      console.error('Error fetching dashboard data:', error);
    }
  };

  const getHealthColor = (score) => {
    if (score >= 80) return '#4caf50';
    if (score >= 60) return '#2196f3';
    if (score >= 40) return '#ff9800';
    return '#f44336';
  };

  const renderMetricCard = (title, value, icon, trend, subtitle) => (
    <Card sx={{ height: '100%' }}>
      <CardContent>
        <Box display="flex" alignItems="center" mb={2}>
          {icon}
          <Typography variant="h6" ml={1}>
            {title}
          </Typography>
        </Box>
        <Typography variant="h4" color="primary">
          {value}
        </Typography>
        {trend && (
          <Box display="flex" alignItems="center" mt={1}>
            {trend > 0 ? <TrendingUp color="success" /> : <TrendingDown color="error" />}
            <Typography variant="body2" ml={1} color={trend > 0 ? 'success.main' : 'error.main'}>
              {trend > 0 ? '+' : ''}{trend}%
            </Typography>
          </Box>
        )}
        {subtitle && (
          <Typography variant="body2" color="text.secondary" mt={1}>
            {subtitle}
          </Typography>
        )}
      </CardContent>
    </Card>
  );

  return (
    <Box className="dashboard-container">
      {/* Health Score Section */}
      <Paper elevation={3} sx={{ p: 3, mb: 3 }}>
        <Typography variant="h5" gutterBottom>
          Financial Health Score
        </Typography>
        <Box display="flex" alignItems="center" mb={2}>
          <Box flex={1} mr={3}>
            <LinearProgress 
              variant="determinate" 
              value={healthScore}
              sx={{ 
                height: 20, 
                borderRadius: 10,
                backgroundColor: '#e0e0e0',
                '& .MuiLinearProgress-bar': {
                  backgroundColor: getHealthColor(healthScore),
                  borderRadius: 10
                }
              }}
            />
          </Box>
          <Typography variant="h3" color={getHealthColor(healthScore)}>
            {healthScore}/100
          </Typography>
        </Box>
        <Typography variant="body1" color="text.secondary">
          {healthScore >= 80 ? 'Excellent financial health' :
           healthScore >= 60 ? 'Good financial condition' :
           healthScore >= 40 ? 'Needs improvement' :
           'Requires immediate attention'}
        </Typography>
      </Paper>

      {/* Key Metrics Grid */}
      <Grid container spacing={3} mb={3}>
        <Grid item xs={12} md={3}>
          {renderMetricCard(
            'Current Ratio',
            keyMetrics.current_ratio || '0.00',
            <AccountBalance color="primary" />,
            keyMetrics.current_ratio_trend,
            'Ideal: 1.5-2.0'
          )}
        </Grid>
        <Grid item xs={12} md={3}>
          {renderMetricCard(
            'Net Margin',
            keyMetrics.net_margin ? `${(keyMetrics.net_margin * 100).toFixed(1)}%` : '0%',
            <AttachMoney color="primary" />,
            keyMetrics.net_margin_trend,
            'Industry avg: 8-12%'
          )}
        </Grid>
        <Grid item xs={12} md={3}>
          {renderMetricCard(
            'Debt to Equity',
            keyMetrics.debt_to_equity || '0.00',
            <AccountBalance color="primary" />,
            keyMetrics.debt_to_equity_trend,
            'Target: < 1.5'
          )}
        </Grid>
        <Grid item xs={12} md={3}>
          {renderMetricCard(
            'Cash Flow',
            keyMetrics.cash_flow ? `$${keyMetrics.cash_flow.toLocaleString()}` : '$0',
            <AttachMoney color="primary" />,
            null,
            'Monthly operating'
          )}
        </Grid>
      </Grid>

      {/* Alerts Section */}
      {alerts.length > 0 && (
        <Paper elevation={3} sx={{ p: 3, mb: 3 }}>
          <Typography variant="h6" gutterBottom color="error">
            <Warning sx={{ verticalAlign: 'middle', mr: 1 }} />
            Important Alerts
          </Typography>
          {alerts.map((alert, index) => (
            <Alert 
              key={index} 
              severity={alert.severity}
              sx={{ mb: 1 }}
              action={
                <Button color="inherit" size="small">
                  View Details
                </Button>
              }
            >
              {alert.message}
            </Alert>
          ))}
        </Paper>
      )}

      {/* Charts Section */}
      <Grid container spacing={3}>
        <Grid item xs={12} md={6}>
          <Paper elevation={3} sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Revenue Trend
            </Typography>
            <LineChart width={500} height={300} data={chartData.revenue}>
              <Line type="monotone" dataKey="value" stroke="#8884d8" strokeWidth={2} />
            </LineChart>
          </Paper>
        </Grid>
        <Grid item xs={12} md={6}>
          <Paper elevation={3} sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Expense Breakdown
            </Typography>
            <PieChart width={500} height={300}>
              <Pie
                data={chartData.expenses}
                cx={250}
                cy={150}
                labelLine={false}
                label={({ name, percent }) => `${name}: ${(percent * 100).toFixed(0)}%`}
                outerRadius={80}
                fill="#8884d8"
                dataKey="value"
              >
                {chartData.expenses?.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={['#0088FE', '#00C49F', '#FFBB28', '#FF8042'][index % 4]} />
                ))}
              </Pie>
            </PieChart>
          </Paper>
        </Grid>
      </Grid>

      {/* Recommendations Section */}
      <Paper elevation={3} sx={{ p: 3, mt: 3 }}>
        <Typography variant="h6" gutterBottom>
          <CheckCircle sx={{ verticalAlign: 'middle', mr: 1, color: 'success.main' }} />
          Top Recommendations
        </Typography>
        <Grid container spacing={2}>
          {[
            'Optimize inventory turnover to improve cash flow',
            'Renegotiate supplier payment terms',
            'Consider refinancing high-interest debt',
            'Implement cost tracking system'
          ].map((rec, index) => (
            <Grid item xs={12} md={6} key={index}>
              <Card variant="outlined">
                <CardContent>
                  <Typography variant="body1">{rec}</Typography>
                  <Box mt={1}>
                    <Chip 
                      label="High Priority" 
                      size="small" 
                      color="error" 
                      variant="outlined"
                    />
                  </Box>
                </CardContent>
              </Card>
            </Grid>
          ))}
        </Grid>
      </Paper>
    </Box>
  );
};

export default Dashboard;