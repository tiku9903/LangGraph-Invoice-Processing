// frontend/src/api.js
import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Health check
export const healthCheck = async () => {
  const response = await api.get('/health');
  return response.data;
};

// Start demo
export const startDemo = async () => {
  const response = await api.post('/start-demo');
  return response.data;
};

// Get pending checkpoints for human review
export const getPendingCheckpoints = async () => {
  const response = await api.get('/human-review/pending');
  return response.data;
};

// Submit human review decision
export const submitDecision = async (checkpointId, decision, reviewerId = 'human_reviewer', notes = '') => {
  const response = await api.post('/human-review/decision', {
    checkpoint_id: checkpointId,
    decision: decision,
    reviewer_id: reviewerId,
    notes: notes,
  });
  return response.data;
};

// Get workflow info
export const getWorkflowInfo = async () => {
  const response = await api.get('/info');
  return response.data;
};

// Create new invoice
export const createInvoice = async (invoiceData) => {
  const response = await api.post('/invoices/create', invoiceData);
  return response.data;
};

export default api;

