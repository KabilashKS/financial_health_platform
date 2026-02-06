import React, { useState } from 'react';
import {
  Box,
  Paper,
  Typography,
  Button,
  LinearProgress,
  Alert,
  List,
  ListItem,
  ListItemIcon,
  ListItemText,
  IconButton
} from '@mui/material';
import {
  CloudUpload,
  InsertDriveFile,
  Delete,
  CheckCircle,
  Error
} from '@mui/icons-material';
import { useDropzone } from 'react-dropzone';
import './FileUpload.css';

const FileUpload = ({ darkMode = false }) => {
  const [files, setFiles] = useState([]);
  const [uploading, setUploading] = useState(false);
  const [progress, setProgress] = useState(0);
  const [error, setError] = useState(null);
  const [success, setSuccess] = useState(false);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    accept: {
      'text/csv': ['.csv'],
      'application/vnd.ms-excel': ['.xls'],
      'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': ['.xlsx'],
      'application/pdf': ['.pdf']
    },
    maxFiles: 5,
    maxSize: 10485760, // 10MB
    onDrop: (acceptedFiles, rejectedFiles) => {
      if (rejectedFiles.length > 0) {
        setError(`Some files were rejected: ${rejectedFiles.map(f => f.file.name).join(', ')}`);
        return;
      }
      
      const newFiles = acceptedFiles.map(file => ({
        file,
        id: Math.random().toString(36).substr(2, 9),
        status: 'pending',
        progress: 0
      }));
      
      setFiles(prev => [...prev, ...newFiles]);
      setError(null);
    }
  });

  const handleUpload = async () => {
    setUploading(true);
    setProgress(0);
    setSuccess(false);
    
    const formData = new FormData();
    files.forEach(fileObj => {
      formData.append('files', fileObj.file);
    });

    // Add business metadata
    formData.append('business_id', '12345');
    formData.append('document_type', 'financial_statement');

    try {
      const response = await fetch('/api/v1/upload/files', {
        method: 'POST',
        body: formData
      });

      // Simulate upload progress
      const interval = setInterval(() => {
        setProgress(prev => {
          if (prev >= 100) {
            clearInterval(interval);
            return 100;
          }
          return prev + 10;
        });
      }, 200);

      const result = await response.json();
      
      if (response.ok) {
        setSuccess(true);
        setFiles(prev => prev.map(f => ({ ...f, status: 'success' })));
      } else {
        setError(result.detail || 'Upload failed');
        setFiles(prev => prev.map(f => ({ ...f, status: 'error' })));
      }
      
      clearInterval(interval);
    } catch (err) {
      setError('Network error during upload');
      setFiles(prev => prev.map(f => ({ ...f, status: 'error' })));
    } finally {
      setUploading(false);
    }
  };

  const removeFile = (id) => {
    setFiles(prev => prev.filter(f => f.id !== id));
  };

  const getStatusIcon = (status) => {
    switch (status) {
      case 'success':
        return <CheckCircle color="success" />;
      case 'error':
        return <Error color="error" />;
      default:
        return <InsertDriveFile />;
    }
  };

  return (
    <Box className="upload-container" sx={{ p: 2 }}>
      <Paper 
        elevation={8} 
        sx={{ 
          p: 4,
          background: darkMode 
            ? 'linear-gradient(135deg, #1e293b 0%, #334155 100%)'
            : 'linear-gradient(135deg, #ffffff 0%, #f8fafc 100%)',
          border: darkMode ? '1px solid rgba(139, 92, 246, 0.2)' : '1px solid rgba(139, 92, 246, 0.1)',
          boxShadow: darkMode 
            ? '0 10px 40px rgba(139, 92, 246, 0.2), 0 4px 20px rgba(0, 0, 0, 0.3)'
            : '0 10px 40px rgba(139, 92, 246, 0.1), 0 4px 20px rgba(0, 0, 0, 0.1)',
        }}
      >
        <Typography variant="h5" gutterBottom align="center">
          Upload Financial Documents
        </Typography>
        
        <Typography variant="body2" color="text.secondary" align="center" gutterBottom>
          Supported formats: CSV, Excel (XLS/XLSX), PDF (text-based exports)
        </Typography>

        {/* Dropzone */}
        <Box
          {...getRootProps()}
          className={`dropzone ${isDragActive ? 'active' : ''}`}
          sx={{
            border: '3px dashed',
            borderColor: isDragActive ? 'secondary.main' : 'primary.main',
            borderRadius: 3,
            p: 4,
            textAlign: 'center',
            cursor: 'pointer',
            mb: 3,
            background: isDragActive 
              ? 'linear-gradient(135deg, rgba(139, 92, 246, 0.1) 0%, rgba(20, 184, 166, 0.1) 100%)'
              : 'linear-gradient(135deg, rgba(139, 92, 246, 0.05) 0%, rgba(20, 184, 166, 0.05) 100%)',
            transition: 'all 0.3s ease',
            '&:hover': {
              borderColor: 'secondary.main',
              background: 'linear-gradient(135deg, rgba(139, 92, 246, 0.15) 0%, rgba(20, 184, 166, 0.15) 100%)',
            }
          }}
        >
          <input {...getInputProps()} />
          <CloudUpload sx={{ 
            fontSize: 64, 
            background: 'linear-gradient(45deg, #8b5cf6 0%, #14b8a6 100%)',
            WebkitBackgroundClip: 'text',
            WebkitTextFillColor: 'transparent',
            mb: 2 
          }} />
          <Typography variant="h6" fontWeight={600}>
            {isDragActive ? 'Drop files here' : 'Drag & drop files here'}
          </Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mt: 1 }}>
            or click to browse files
          </Typography>
          <Typography variant="caption" color="text.secondary" sx={{ mt: 2, display: 'block' }}>
            Maximum file size: 10MB per file
          </Typography>
        </Box>

        {/* Error Alert */}
        {error && (
          <Alert severity="error" sx={{ mb: 2 }} onClose={() => setError(null)}>
            {error}
          </Alert>
        )}

        {/* Success Alert */}
        {success && (
          <Alert severity="success" sx={{ mb: 2 }}>
            Files uploaded successfully! Processing analysis...
          </Alert>
        )}

        {/* File List */}
        {files.length > 0 && (
          <Paper variant="outlined" sx={{ p: 2, mb: 3 }}>
            <Typography variant="subtitle1" gutterBottom>
              Selected Files ({files.length})
            </Typography>
            <List>
              {files.map(fileObj => (
                <ListItem
                  key={fileObj.id}
                  secondaryAction={
                    <IconButton 
                      edge="end" 
                      onClick={() => removeFile(fileObj.id)}
                      disabled={uploading}
                    >
                      <Delete />
                    </IconButton>
                  }
                >
                  <ListItemIcon>
                    {getStatusIcon(fileObj.status)}
                  </ListItemIcon>
                  <ListItemText
                    primary={fileObj.file.name}
                    secondary={`${(fileObj.file.size / 1024 / 1024).toFixed(2)} MB`}
                  />
                </ListItem>
              ))}
            </List>
          </Paper>
        )}

        {/* Upload Progress */}
        {uploading && (
          <Box sx={{ mb: 3 }}>
            <Typography variant="body2" gutterBottom>
              Uploading... {progress}%
            </Typography>
            <LinearProgress 
              variant="determinate" 
              value={progress}
              sx={{ height: 8, borderRadius: 4 }}
            />
          </Box>
        )}

        {/* Action Buttons */}
        <Box display="flex" justifyContent="center" gap={2} mt={3}>
          <Button
            variant="outlined"
            size="large"
            onClick={() => setFiles([])}
            disabled={files.length === 0 || uploading}
            sx={{
              borderRadius: 8,
              px: 4,
              py: 1.5,
              textTransform: 'none',
              fontWeight: 500,
              borderColor: 'secondary.main',
              color: 'secondary.main',
              '&:hover': {
                borderColor: 'secondary.dark',
                backgroundColor: 'secondary.light',
                color: 'secondary.dark',
              }
            }}
          >
            Clear All
          </Button>
          
          <Button
            variant="contained"
            size="large"
            startIcon={<CloudUpload />}
            onClick={handleUpload}
            disabled={files.length === 0 || uploading}
            sx={{
              borderRadius: 8,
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
            {uploading ? 'Uploading...' : 'Upload & Analyze'}
          </Button>
        </Box>
      </Paper>

      {/* Information Section */}
      <Paper 
        elevation={4} 
        sx={{ 
          p: 3, 
          mt: 3,
          background: darkMode 
            ? 'linear-gradient(135deg, #0f172a 0%, #1e293b 100%)'
            : 'linear-gradient(135deg, #f8fafc 0%, #ffffff 100%)',
          border: darkMode ? '1px solid rgba(20, 184, 166, 0.2)' : '1px solid rgba(20, 184, 166, 0.1)',
          boxShadow: darkMode 
            ? '0 8px 32px rgba(20, 184, 166, 0.15), 0 2px 16px rgba(0, 0, 0, 0.2)'
            : '0 8px 32px rgba(20, 184, 166, 0.08), 0 2px 16px rgba(0, 0, 0, 0.05)',
        }}
      >
        <Typography variant="h6" gutterBottom>
          Supported Documents
        </Typography>
        <Grid container spacing={2}>
          <Grid item xs={12} md={6}>
            <Typography variant="subtitle2" color="primary" gutterBottom>
              Financial Statements
            </Typography>
            <Typography variant="body2">
              • Balance Sheets (CSV, Excel)<br/>
              • Income Statements (CSV, Excel)<br/>
              • Cash Flow Statements (CSV, Excel)
            </Typography>
          </Grid>
          <Grid item xs={12} md={6}>
            <Typography variant="subtitle2" color="primary" gutterBottom>
              Additional Documents
            </Typography>
            <Typography variant="body2">
              • Bank Statements (PDF)<br/>
              • Tax Returns (PDF)<br/>
              • GST Returns (CSV, Excel)
            </Typography>
          </Grid>
        </Grid>
        
        <Alert severity="info" sx={{ mt: 2 }}>
          <Typography variant="body2">
            For accurate analysis, ensure documents cover at least 12 months of financial data.
            All uploaded data is encrypted and stored securely.
          </Typography>
        </Alert>
      </Paper>
    </Box>
  );
};

export default FileUpload;