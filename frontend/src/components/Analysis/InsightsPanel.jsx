import React, { useState, useEffect } from 'react';
import {
  Card,
  CardContent,
  Typography,
  Grid,
  Chip,
  Box,
  Tabs,
  Tab,
  Accordion,
  AccordionSummary,
  AccordionDetails,
  Button,
  Alert
} from '@mui/material';
import {
  ExpandMore,
  TrendingUp,
  TrendingDown,
  Warning,
  Info,
  Recommend
} from '@mui/icons-material';
import { 
  BarChart, 
  Bar, 
  LineChart, 
  Line, 
  PieChart, 
  Pie, 
  Cell,
  XAxis, 
  YAxis, 
  CartesianGrid, 
  Tooltip, 
  Legend,
  ResponsiveContainer
} from 'recharts';
import { apiService } from '../../services/api';
import { useTranslation } from '../../services/translation';

const InsightsPanel = () => {
  const [tabValue, setTabValue] = useState(0);
  const [insights, setInsights] = useState([]);
  const [metrics, setMetrics] = useState({});
  const [recommendations, setRecommendations] = useState([]);
  const [loading, setLoading] = useState(true);
  const { t } = useTranslation();

  useEffect(() => {
    fetchInsightsData();
  }, []);

  const fetchInsightsData = async () => {
    try {
      setLoading(true);
      const [insightsData, metricsData, recsData] = await Promise.all([
        apiService.getDetailedInsights(),
        apiService.getMetrics(),
        apiService.getRecommendations()
      ]);
      
      setInsights(insightsData);
      setMetrics(metricsData);
      setRecommendations(recsData);
    } catch (error) {
      console.error('Error fetching insights:', error);
    } finally {
      setLoading(false);
    }
  };

  const renderMetricChart = () => {
    const chartData = [
      { name: t('current_ratio'), value: metrics.current_ratio || 0 },
      { name: t('quick_ratio'), value: metrics.quick_ratio || 0 },
      { name: t('gross_margin'), value: (metrics.gross_margin || 0) / 100 },
      { name: t('net_margin'), value: (metrics.net_margin || 0) / 100 },
      { name: t('roe'), value: (metrics.roe || 0) / 100 }
    ];

    return (
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={chartData}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="name" />
          <YAxis />
          <Tooltip />
          <Legend />
          <Bar dataKey="value" fill="#8884d8" name={t('metric_value')} />
        </BarChart>
      </ResponsiveContainer>
    );
  };

  const renderTrendChart = () => {
    const trendData = [
      { month: 'Jan', revenue: 4000, profit: 2400 },
      { month: 'Feb', revenue: 3000, profit: 1398 },
      { month: 'Mar', revenue: 9800, profit: 2000 },
      { month: 'Apr', revenue: 3908, profit: 2780 },
      { month: 'May', revenue: 4800, profit: 1890 },
      { month: 'Jun', revenue: 3800, profit: 2390 }
    ];

    return (
      <ResponsiveContainer width="100%" height={300}>
        <LineChart data={trendData}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="month" />
          <YAxis />
          <Tooltip />
          <Legend />
          <Line type="monotone" dataKey="revenue" stroke="#8884d8" />
          <Line type="monotone" dataKey="profit" stroke="#82ca9d" />
        </LineChart>
      </ResponsiveContainer>
    );
  };

  const RiskIndicator = ({ level, label }) => {
    const getColor = () => {
      switch(level) {
        case 'high': return '#f44336';
        case 'medium': return '#ff9800';
        case 'low': return '#4caf50';
        default: return '#9e9e9e';
      }
    };

    return (
      <Box display="flex" alignItems="center" mb={1}>
        <Box
          sx={{
            width: 12,
            height: 12,
            borderRadius: '50%',
            backgroundColor: getColor(),
            mr: 1
          }}
        />
        <Typography variant="body2">{label}</Typography>
      </Box>
    );
  };

  return (
    <div className="insights-panel">
      <Typography variant="h4" gutterBottom>
        {t('financial_insights')}
      </Typography>

      <Tabs 
        value={tabValue} 
        onChange={(e, newValue) => setTabValue(newValue)}
        sx={{ mb: 3 }}
      >
        <Tab label={t('overview')} />
        <Tab label={t('metrics')} />
        <Tab label={t('risks')} />
        <Tab label={t('recommendations')} />
        <Tab label={t('forecasts')} />
      </Tabs>

      {tabValue === 0 && (
        <Grid container spacing={3}>
          <Grid item xs={12}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  {t('key_insights')}
                </Typography>
                <Grid container spacing={2}>
                  {insights.slice(0, 4).map((insight, index) => (
                    <Grid item xs={12} md={6} key={index}>
                      <Alert 
                        severity={insight.severity || 'info'}
                        icon={insight.icon === 'trending_up' ? <TrendingUp /> : 
                              insight.icon === 'warning' ? <Warning /> : <Info />}
                      >
                        <Typography variant="body2">
                          {insight.message}
                        </Typography>
                      </Alert>
                    </Grid>
                  ))}
                </Grid>
              </CardContent>
            </Card>
          </Grid>

          <Grid item xs={12} md={8}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  {t('financial_trends')}
                </Typography>
                {renderTrendChart()}
              </CardContent>
            </Card>
          </Grid>

          <Grid item xs={12} md={4}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  {t('risk_levels')}
                </Typography>
                <RiskIndicator level="high" label={t('liquidity_risk')} />
                <RiskIndicator level="medium" label={t('credit_risk')} />
                <RiskIndicator level="low" label={t('market_risk')} />
                <RiskIndicator level="low" label={t('operational_risk')} />
              </CardContent>
            </Card>
          </Grid>
        </Grid>
      )}

      {tabValue === 1 && (
        <Card>
          <CardContent>
            <Typography variant="h6" gutterBottom>
              {t('financial_metrics')}
            </Typography>
            {renderMetricChart()}
            
            <Box mt={3}>
              <Grid container spacing={2}>
                {Object.entries(metrics).map(([key, value]) => (
                  <Grid item xs={6} md={3} key={key}>
                    <Card variant="outlined">
                      <CardContent>
                        <Typography variant="body2" color="text.secondary">
                          {t(key)}
                        </Typography>
                        <Typography variant="h6">
                          {typeof value === 'number' ? value.toFixed(2) : value}
                        </Typography>
                      </CardContent>
                    </Card>
                  </Grid>
                ))}
              </Grid>
            </Box>
          </CardContent>
        </Card>
      )}

      {tabValue === 3 && (
        <Card>
          <CardContent>
            <Typography variant="h6" gutterBottom>
              {t('actionable_recommendations')}
            </Typography>
            
            {recommendations.map((rec, index) => (
              <Accordion key={index}>
                <AccordionSummary expandIcon={<ExpandMore />}>
                  <Box display="flex" alignItems="center" width="100%">
                    <Recommend sx={{ mr: 2, color: rec.priority === 'high' ? '#f44336' : 
                                               rec.priority === 'medium' ? '#ff9800' : '#4caf50' }} />
                    <Typography variant="subtitle1">{rec.title}</Typography>
                    <Chip 
                      label={rec.priority} 
                      size="small" 
                      sx={{ ml: 'auto' }}
                      color={rec.priority === 'high' ? 'error' : 
                             rec.priority === 'medium' ? 'warning' : 'success'}
                    />
                  </Box>
                </AccordionSummary>
                <AccordionDetails>
                  <Typography variant="body2" paragraph>
                    {rec.description}
                  </Typography>
                  <Grid container spacing={2}>
                    <Grid item xs={6} md={3}>
                      <Typography variant="caption" color="text.secondary">
                        {t('impact')}
                      </Typography>
                      <Typography variant="body2">
                        {rec.impact}
                      </Typography>
                    </Grid>
                    <Grid item xs={6} md={3}>
                      <Typography variant="caption" color="text.secondary">
                        {t('difficulty')}
                      </Typography>
                      <Typography variant="body2">
                        {rec.difficulty}
                      </Typography>
                    </Grid>
                    <Grid item xs={6} md={3}>
                      <Typography variant="caption" color="text.secondary">
                        {t('timeline')}
                      </Typography>
                      <Typography variant="body2">
                        {rec.timeline}
                      </Typography>
                    </Grid>
                    <Grid item xs={6} md={3}>
                      <Button 
                        variant="contained" 
                        size="small"
                        onClick={() => {/* Implement action */}}
                      >
                        {t('implement')}
                      </Button>
                    </Grid>
                  </Grid>
                </AccordionDetails>
              </Accordion>
            ))}
          </CardContent>
        </Card>
      )}
    </div>
  );
};

export default InsightsPanel;