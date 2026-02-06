import React, { useState, useEffect } from 'react';
import {
  Container,
  Paper,
  Typography,
  Box,
  Grid,
  Card,
  CardContent,
  Button,
  LinearProgress,
  Alert,
  Tabs,
  Tab,
  Chip,
  ThemeProvider,
  createTheme,
  CssBaseline,
  Switch,
  FormControlLabel,
} from '@mui/material';
import {
  TrendingUp,
  AccountBalance,
  AttachMoney,
  Warning,
  CheckCircle,
  Upload,
  Analytics,
  Description,
  Language,
  Download,
  Brightness4,
  Brightness7,
} from '@mui/icons-material';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

function TabPanel({ children, value, index }) {
  return (
    <div hidden={value !== index}>
      {value === index && <Box sx={{ p: 3 }}>{children}</Box>}
    </div>
  );
}

const darkTheme = createTheme({
  palette: {
    mode: 'dark',
    primary: {
      main: '#8b5cf6',
      light: '#a78bfa',
      dark: '#7c3aed',
    },
    secondary: {
      main: '#14b8a6',
      light: '#5eead4',
      dark: '#0d9488',
    },
    background: {
      default: '#0f172a',
      paper: '#1e293b',
    },
    text: {
      primary: '#f1f5f9',
      secondary: '#cbd5e1',
    },
    success: {
      main: '#10b981',
    },
    warning: {
      main: '#f59e0b',
    },
    error: {
      main: '#ef4444',
    },
  },
  typography: {
    fontFamily: "'Poppins', sans-serif",
    h1: {
      fontFamily: "'Montserrat', sans-serif",
    },
    h2: {
      fontFamily: "'Montserrat', sans-serif",
    },
    h3: {
      fontFamily: "'Montserrat', sans-serif",
    },
    h4: {
      fontFamily: "'Montserrat', sans-serif",
    },
    h5: {
      fontFamily: "'Montserrat', sans-serif",
    },
    h6: {
      fontFamily: "'Montserrat', sans-serif",
    },
  },
  shape: {
    borderRadius: 12,
  },
});

const lightTheme = createTheme({
  palette: {
    mode: 'light',
    primary: {
      main: '#7c3aed',
      light: '#8b5cf6',
      dark: '#6d28d9',
    },
    secondary: {
      main: '#0d9488',
      light: '#14b8a6',
      dark: '#0f766e',
    },
    background: {
      default: '#f8fafc',
      paper: '#ffffff',
    },
    text: {
      primary: '#1e293b',
      secondary: '#64748b',
    },
    success: {
      main: '#059669',
    },
    warning: {
      main: '#d97706',
    },
    error: {
      main: '#dc2626',
    },
  },
  typography: {
    fontFamily: "'Poppins', sans-serif",
    h1: {
      fontFamily: "'Montserrat', sans-serif",
    },
    h2: {
      fontFamily: "'Montserrat', sans-serif",
    },
    h3: {
      fontFamily: "'Montserrat', sans-serif",
    },
    h4: {
      fontFamily: "'Montserrat', sans-serif",
    },
    h5: {
      fontFamily: "'Montserrat', sans-serif",
    },
    h6: {
      fontFamily: "'Montserrat', sans-serif",
    },
  },
  shape: {
    borderRadius: 12,
  },
});

function App() {
  const [tabValue, setTabValue] = useState(0);
  const [healthScore, setHealthScore] = useState(75);
  const [demoData, setDemoData] = useState(null);
  const [hindiTerms, setHindiTerms] = useState([]);
  const [language, setLanguage] = useState('en');
  const [darkMode, setDarkMode] = useState(false);
  const [file, setFile] = useState(null);
  const [isUploading, setIsUploading] = useState(false);
  const [uploadStatus, setUploadStatus] = useState('');
  const [reportStatus, setReportStatus] = useState('');

  useEffect(() => {
    const mockData = {
      months: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
      revenue: [120000, 135000, 125000, 145000, 160000, 155000],
      expenses: [80000, 85000, 82000, 90000, 95000, 92000],
      profit: [40000, 50000, 43000, 55000, 65000, 63000],
      ratios: {
        'Current Ratio': 2.5,
        'Debt to Equity': 0.8,
        'Gross Margin': '35%',
        'Net Margin': '28%'
      }
    };
    setDemoData(mockData);

    const terms = [
      { english: 'Current Ratio', hindi: 'चालू अनुपात' },
      { english: 'Debt to Equity', hindi: 'ऋण से इक्विटी' },
      { english: 'Gross Margin', hindi: 'सकल मार्जिन' },
      { english: 'Net Margin', hindi: 'शुद्ध मार्जिन' }
    ];
    setHindiTerms(terms);
  }, []);

  const toggleLanguage = () => {
    setLanguage(language === 'en' ? 'hi' : 'en');
  };

  const handleFileUpload = async (event) => {
    const uploadedFile = event.target.files[0];
    if (!uploadedFile) return;

    setFile(uploadedFile);
    setIsUploading(true);
    setUploadStatus('');

    try {
      const formData = new FormData();
      formData.append('file', uploadedFile);

      const response = await fetch('http://localhost:8000/upload', {
        method: 'POST',
        body: formData,
      });

      const result = await response.json();

      if (response.ok) {
        setUploadStatus(
          language === 'hi' 
            ? 'फाइल सफलतापूर्वक अपलोड हो गई'
            : 'File uploaded successfully'
        );
      } else {
        setUploadStatus(
          language === 'hi' 
            ? 'अपलोड विफल: कृपया फिर से कोशिश करें'
            : 'Upload failed: Please try again'
        );
      }
    } catch (error) {
      setUploadStatus(
        language === 'hi' 
          ? 'अपलोड विफल: कृपया फिर से कोशिश करें'
          : 'Upload failed: Please try again'
      );
    } finally {
      setIsUploading(false);
    }
  };

  const generateReport = async (reportType) => {
    setReportStatus('');
    
    try {
      // Mock report generation - create PDF client-side
      setReportStatus(
        language === 'hi' 
          ? 'रिपोर्ट जेनरेट हो रही है...'
          : 'Generating report...'
      );

      // Simulate processing time
      await new Promise(resolve => setTimeout(resolve, 2000));

      // Create a simple text-based report
      const reportContent = generateReportContent(reportType, language);
      const blob = new Blob([reportContent], { type: 'text/plain' });
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `${reportType}-${new Date().toISOString().split('T')[0]}.txt`;
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(url);
      document.body.removeChild(a);
      
      setReportStatus(
        language === 'hi' 
          ? `${reportType.replace('-', ' ')} रिपोर्ट सफलतापूर्वक जेनरेट की गई`
          : `${reportType.replace('-', ' ')} generated successfully`
      );
    } catch (error) {
      setReportStatus(
        language === 'hi' 
          ? 'रिपोर्ट जेनरेट करने में विफल'
          : 'Failed to generate report'
      );
    }
  };

  const generateReportContent = (reportType, lang) => {
    const date = new Date().toLocaleDateString();
    const isHindi = lang === 'hi';
    
    if (reportType === 'health-report') {
      return isHindi ? `
वित्तीय स्वास्थ्य रिपोर्ट
====================
दिनांक: ${date}

वित्तीय स्वास्थ्य स्कोर: ${healthScore}/100

मुख्य मेट्रिक्स:
- वर्तमान अनुपात: 2.5 (आदर्श: 1.5-2.0)
- ऋण से इक्विटी: 0.8 (अच्छा)
- सकल मार्जिन: 35% (उत्कृष्ट)
- शुद्ध मार्जिन: 28% (उत्कृष्ट)

वित्तीय रुझान:
- आय: स्थिर वृद्धि
- व्यय: नियंत्रित
- लाभ: सकारात्मक प्रवाह

सिफारिशें:
1. वर्तमान वित्तीय प्रथाओं को बनाए रखें
2. नकदी प्रवाह प्रबंधन पर ध्यान दें
3. नियमित रूप से वित्तीय समीक्षा करें

यह रिपोर्ट डेमो उद्देश्यों के लिए जेनरेट की गई है।
      ` : `
Financial Health Report
======================
Date: ${date}

Financial Health Score: ${healthScore}/100

Key Metrics:
- Current Ratio: 2.5 (Ideal: 1.5-2.0)
- Debt to Equity: 0.8 (Good)
- Gross Margin: 35% (Excellent)
- Net Margin: 28% (Excellent)

Financial Trends:
- Revenue: Steady growth
- Expenses: Controlled
- Profit: Positive flow

Recommendations:
1. Maintain current financial practices
2. Focus on cash flow management
3. Regular financial reviews

This report is generated for demo purposes.
      `;
    } else {
      return isHindi ? `
निवेशक रिपोर्ट
==============
दिनांक: ${date}

कंपनी वित्तीय सारांश
===================

वित्तीय प्रदर्शन:
- वार्षिक आय: ₹18,00,000
- वार्षिक लाभ: ₹5,04,000
- लाभ मार्जिन: 28%

विकास मेट्रिक्स:
- मासिक वृद्धि दर: 8.5%
- ग्राहक प्रतिधारण: 85%
- बाजार हिस्सा: बढ़ता हुआ

निवेशक हिलाइट्स:
- मजबूत वित्तीय स्थिति
- स्थिर लाभकारीता
- अच्छी वृद्धि क्षमता
- कम जोखिम प्रोफाइल

यह रिपोर्ट डेमो उद्देश्यों के लिए जेनरेट की गई है।
      ` : `
Investor Report
===============
Date: ${date}

Company Financial Summary
========================

Financial Performance:
- Annual Revenue: ₹18,00,000
- Annual Profit: ₹5,04,000
- Profit Margin: 28%

Growth Metrics:
- Monthly Growth Rate: 8.5%
- Customer Retention: 85%
- Market Share: Growing

Investor Highlights:
- Strong financial position
- Consistent profitability
- Good growth potential
- Low risk profile

This report is generated for demo purposes.
      `;
    }
  };

  const renderMetricCard = (title, value, icon, subtitle) => (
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
        <Typography variant="body2" color="text.secondary">
          {subtitle}
        </Typography>
      </CardContent>
    </Card>
  );

  const getHealthStatus = (score) => {
    if (score >= 80) return language === 'hi' ? 'उत्कृष्ट' : 'Excellent';
    if (score >= 60) return language === 'hi' ? 'अच्छा' : 'Good';
    if (score >= 40) return language === 'hi' ? 'औसत' : 'Average';
    return language === 'hi' ? 'कमजोर' : 'Poor';
  };

  const getHealthColor = (score) => {
    if (score >= 80) return '#4caf50';
    if (score >= 60) return '#2196f3';
    if (score >= 40) return '#ff9800';
    return '#f44336';
  };

  return (
    <ThemeProvider theme={darkMode ? darkTheme : lightTheme}>
      <CssBaseline />
      <Container maxWidth="xl" sx={{ mt: 2, mb: 4 }}>
        <Paper elevation={3} sx={{ mb: 3, borderRadius: 2 }}>
          <Box sx={{ p: 3, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <Box>
              <Typography variant="h4">
                {language === 'hi' ? 'वित्तीय स्वास्थ्य प्लेटफॉर्म' : 'Financial Health Platform'}
              </Typography>
              <Typography variant="body1" color="text.secondary">
                {language === 'hi' ? 'एसएमई के लिए एआई-संचालित वित्तीय विश्लेषण' : 'AI-powered financial analysis for SMEs'}
              </Typography>
            </Box>
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
              <FormControlLabel
                control={
                  <Switch
                    checked={darkMode}
                    onChange={() => setDarkMode(!darkMode)}
                    icon={<Brightness7 />}
                    checkedIcon={<Brightness4 />}
                  />
                }
                label=""
              />
              <Button
                variant="outlined"
                startIcon={<Language />}
                onClick={toggleLanguage}
              >
                {language === 'en' ? 'हिंदी' : 'English'}
              </Button>
            </Box>
          </Box>

          <Box sx={{ borderBottom: 1, borderColor: 'divider' }}>
            <Tabs value={tabValue} onChange={(e, v) => setTabValue(v)}>
              <Tab icon={<Analytics />} label={language === 'hi' ? 'डैशबोर्ड' : 'Dashboard'} />
              <Tab icon={<Upload />} label={language === 'hi' ? 'अपलोड' : 'Upload'} />
              <Tab icon={<Description />} label={language === 'hi' ? 'रिपोर्ट' : 'Reports'} />
            </Tabs>
          </Box>

          <TabPanel value={tabValue} index={0}>
            <Typography variant="h5" gutterBottom>
              {language === 'hi' ? 'वित्तीय स्वास्थ्य स्कोर' : 'Financial Health Score'}
            </Typography>
            <Box display="flex" alignItems="center" mb={3}>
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
              <Box textAlign="center">
                <Typography variant="h2" color={getHealthColor(healthScore)}>
                  {healthScore}/100
                </Typography>
                <Typography variant="body1" color="text.secondary">
                  {getHealthStatus(healthScore)}
                </Typography>
              </Box>
            </Box>

            <Grid container spacing={3} mb={3}>
              <Grid item xs={12} md={3}>
                {renderMetricCard(
                  language === 'hi' ? 'चालू अनुपात' : 'Current Ratio',
                  '2.5',
                  <AccountBalance color="primary" />,
                  language === 'hi' ? 'आदर्श: 1.5-2.0' : 'Ideal: 1.5-2.0'
                )}
              </Grid>
              <Grid item xs={12} md={3}>
                {renderMetricCard(
                  language === 'hi' ? 'लाभ मार्जिन' : 'Profit Margin',
                  '15.5%',
                  <AttachMoney color="primary" />,
                  language === 'hi' ? 'औसत: 8-12%' : 'Industry avg: 8-12%'
                )}
              </Grid>
              <Grid item xs={12} md={3}>
                {renderMetricCard(
                  language === 'hi' ? 'नकदी प्रवाह' : 'Cash Flow',
                  '₹1,25,000',
                  <TrendingUp color="primary" />,
                  language === 'hi' ? 'मासिक औसत' : 'Monthly average'
                )}
              </Grid>
              <Grid item xs={12} md={3}>
                {renderMetricCard(
                  language === 'hi' ? 'जोखिम स्तर' : 'Risk Level',
                  language === 'hi' ? 'मध्यम' : 'Medium',
                  <Warning color="warning" />,
                  language === 'hi' ? 'स्थिर' : 'Stable'
                )}
              </Grid>
            </Grid>

            {demoData && (
              <Grid container spacing={3} mb={3}>
                <Grid item xs={12} md={8}>
                  <Paper elevation={2} sx={{ p: 3, borderRadius: 2 }}>
                    <Typography variant="h6" gutterBottom>
                      {language === 'hi' ? 'वित्तीय रुझान' : 'Financial Trends'}
                    </Typography>
                    <ResponsiveContainer width="100%" height={300}>
                      <LineChart data={demoData.months.map((month, i) => ({
                        month,
                        revenue: demoData.revenue[i],
                        expenses: demoData.expenses[i],
                        profit: demoData.profit[i]
                      }))}>
                        <CartesianGrid strokeDasharray="3 3" />
                        <XAxis dataKey="month" />
                        <YAxis />
                        <Tooltip />
                        <Line type="monotone" dataKey="revenue" stroke="#8884d8" name={language === 'hi' ? 'आय' : 'Revenue'} />
                        <Line type="monotone" dataKey="expenses" stroke="#ff8042" name={language === 'hi' ? 'व्यय' : 'Expenses'} />
                        <Line type="monotone" dataKey="profit" stroke="#82ca9d" name={language === 'hi' ? 'लाभ' : 'Profit'} />
                      </LineChart>
                    </ResponsiveContainer>
                  </Paper>
                </Grid>

                <Grid item xs={12} md={4}>
                  <Paper elevation={2} sx={{ p: 3, borderRadius: 2 }}>
                    <Typography variant="h6" gutterBottom>
                      {language === 'hi' ? 'वित्तीय अनुपात' : 'Financial Ratios'}
                    </Typography>
                    <Box>
                      {demoData.ratios && Object.entries(demoData.ratios).map(([key, value]) => (
                        <Box key={key} sx={{ mb: 2, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                          <Typography variant="body2">
                            {hindiTerms.find(t => t.english.toLowerCase() === key.toLowerCase())?.hindi || key}
                          </Typography>
                          <Chip label={value} color="primary" size="small" />
                        </Box>
                      ))}
                    </Box>
                  </Paper>
                </Grid>
              </Grid>
            )}

            <Paper elevation={2} sx={{ p: 3, borderRadius: 2 }}>
              <Typography variant="h6" gutterBottom sx={{ display: 'flex', alignItems: 'center' }}>
                <CheckCircle sx={{ mr: 1, color: 'success.main' }} />
                {language === 'hi' ? 'सिफारिशें' : 'Recommendations'}
              </Typography>
              <Grid container spacing={2}>
                {[
                  language === 'hi' ? 'कामकाजी पूंजी प्रबंधन को अनुकूलित करें' : 'Optimize working capital management',
                  language === 'hi' ? 'लागत कम करने के लिए व्यय श्रेणियों की समीक्षा करें' : 'Review expense categories for cost reduction',
                  language === 'hi' ? 'राजस्व धाराओं में विविधता लाने पर विचार करें' : 'Consider diversifying revenue streams'
                ].map((rec, index) => (
                  <Grid item xs={12} key={index}>
                    <Alert severity="info" icon={false}>
                      <Typography variant="body2">{rec}</Typography>
                    </Alert>
                  </Grid>
                ))}
              </Grid>
            </Paper>
          </TabPanel>

          <TabPanel value={tabValue} index={1}>
            <Typography variant="h5" gutterBottom>
              {language === 'hi' ? 'वित्तीय दस्तावेज़ अपलोड करें' : 'Upload Financial Documents'}
            </Typography>
            <Paper 
              elevation={6} 
              sx={{ 
                p: 4, 
                textAlign: 'center',
                background: darkMode 
                  ? 'linear-gradient(135deg, #1e293b 0%, #334155 100%)'
                  : 'linear-gradient(135deg, #ffffff 0%, #f8fafc 100%)',
                border: darkMode ? '1px solid rgba(139, 92, 246, 0.2)' : '1px solid rgba(139, 92, 246, 0.1)',
                boxShadow: darkMode 
                  ? '0 10px 40px rgba(139, 92, 246, 0.2), 0 4px 20px rgba(0, 0, 0, 0.3)'
                  : '0 10px 40px rgba(139, 92, 246, 0.1), 0 4px 20px rgba(0, 0, 0, 0.1)',
              }}
            >
              <input
                type="file"
                style={{ display: 'none' }}
                id="file-upload"
                accept=".csv,.xlsx,.pdf"
                onChange={handleFileUpload}
                disabled={isUploading}
              />
              <label htmlFor="file-upload">
                <Button
                  variant="contained"
                  component="span"
                  startIcon={isUploading ? <div /> : <Upload />}
                  size="large"
                  disabled={isUploading}
                  sx={{
                    borderRadius: 3,
                    px: 4,
                    py: 1.5,
                    textTransform: 'none',
                    fontWeight: 600,
                    background: 'linear-gradient(45deg, #8b5cf6 0%, #14b8a6 100%)',
                    '&:hover': {
                      background: 'linear-gradient(45deg, #7c3aed 0%, #0d9488 100%)',
                    },
                    '&:disabled': {
                      background: 'grey.300',
                    }
                  }}
                >
                  {isUploading 
                    ? (language === 'hi' ? 'अपलोड हो रहा है...' : 'Uploading...')
                    : (language === 'hi' ? 'फाइल अपलोड करें' : 'Upload File')
                  }
                </Button>
              </label>
              <Typography variant="body2" color="text.secondary" sx={{ mt: 2 }}>
                {language === 'hi' ? 'समर्थित प्रारूप: CSV, Excel, PDF' : 'Supported formats: CSV, Excel, PDF'}
              </Typography>
              {uploadStatus && (
                <Alert 
                  severity={uploadStatus.includes('Error') || uploadStatus.includes('त्रुटि') ? 'error' : 'success'} 
                  sx={{ mt: 2 }}
                >
                  {uploadStatus}
                </Alert>
              )}
            </Paper>
          </TabPanel>

          <TabPanel value={tabValue} index={2}>
            <Typography variant="h5" gutterBottom>
              {language === 'hi' ? 'वित्तीय रिपोर्ट' : 'Financial Reports'}
            </Typography>
            
            {reportStatus && (
              <Alert 
                severity={reportStatus.includes('Error') || reportStatus.includes('त्रुटि') ? 'error' : 'success'} 
                sx={{ mb: 3 }}
              >
                {reportStatus}
              </Alert>
            )}
            
            <Grid container spacing={3}>
              <Grid item xs={12} md={6}>
                <Card sx={{ height: '100%' }}>
                  <CardContent>
                    <Typography variant="h6" gutterBottom>
                      {language === 'hi' ? 'स्वास्थ्य रिपोर्ट' : 'Health Report'}
                    </Typography>
                    <Typography variant="body2" paragraph>
                      {language === 'hi' ? 'वित्तीय स्वास्थ्य विश्लेषण' : 'Financial health analysis'}
                    </Typography>
                    <Button 
                      variant="contained" 
                      startIcon={<Download />}
                      onClick={() => generateReport('health-report')}
                    >
                      {language === 'hi' ? 'जनरेट करें' : 'Generate'}
                    </Button>
                  </CardContent>
                </Card>
              </Grid>
              
              <Grid item xs={12} md={6}>
                <Card sx={{ height: '100%' }}>
                  <CardContent>
                    <Typography variant="h6" gutterBottom>
                      {language === 'hi' ? 'निवेशक रिपोर्ट' : 'Investor Report'}
                    </Typography>
                    <Typography variant="body2" paragraph>
                      {language === 'hi' ? 'निवेशक-तैयार वित्तीय सारांश' : 'Investor-ready financial summary'}
                    </Typography>
                    <Button 
                      variant="outlined"
                      onClick={() => generateReport('investor-report')}
                    >
                      {language === 'hi' ? 'जनरेट करें' : 'Generate'}
                    </Button>
                  </CardContent>
                </Card>
              </Grid>
            </Grid>
          </TabPanel>
        </Paper>
      </Container>
    </ThemeProvider>
  );
}

export default App;
