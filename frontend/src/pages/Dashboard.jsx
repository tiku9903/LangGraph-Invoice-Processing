// frontend/src/pages/Dashboard.jsx
import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { healthCheck, getPendingCheckpoints } from '../api';
import CreateInvoiceModal from '../components/CreateInvoiceModal';
import InvoiceCard from '../components/InvoiceCard';
import WorkflowVisualization from '../components/WorkflowVisualization';

function Dashboard() {
  const [backendStatus, setBackendStatus] = useState('checking');
  const [pendingCount, setPendingCount] = useState(0);
  const [showCreateModal, setShowCreateModal] = useState(false);
  const [recentInvoices, setRecentInvoices] = useState([]);
  const navigate = useNavigate();

  useEffect(() => {
    checkBackendHealth();
    loadPendingCount();
    // Refresh every 10 seconds
    const interval = setInterval(() => {
      checkBackendHealth();
      loadPendingCount();
    }, 10000);
    return () => clearInterval(interval);
  }, []);

  const checkBackendHealth = async () => {
    try {
      await healthCheck();
      setBackendStatus('healthy');
    } catch (error) {
      setBackendStatus('unhealthy');
      console.error('Backend health check failed:', error);
    }
  };

  const loadPendingCount = async () => {
    try {
      const data = await getPendingCheckpoints();
      setPendingCount(data.length);
      // Get recent invoices (last 5)
      setRecentInvoices(data.slice(0, 5));
    } catch (error) {
      console.error('Failed to load pending count:', error);
    }
  };

  const handleInvoiceCreated = () => {
    setShowCreateModal(false);
    loadPendingCount();
    // Redirect to review page after a moment
    setTimeout(() => {
      navigate('/review');
    }, 1000);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100">
      {/* Header */}
      <div className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex justify-between items-center">
            <div>
              <h1 className="text-3xl font-bold text-gray-900">
                Invoice Processing System
              </h1>
              <p className="text-gray-600 mt-1">
                LangGraph-powered workflow with Human-in-the-Loop
              </p>
            </div>
            <div className="flex items-center gap-4">
              <div className={`flex items-center gap-2 px-4 py-2 rounded-lg ${
                backendStatus === 'healthy' 
                  ? 'bg-green-50 text-green-700 border border-green-200' 
                  : 'bg-red-50 text-red-700 border border-red-200'
              }`}>
                <div className={`w-2 h-2 rounded-full ${
                  backendStatus === 'healthy' ? 'bg-green-500' : 'bg-red-500'
                } animate-pulse`}></div>
                <span className="text-sm font-medium">
                  {backendStatus === 'healthy' ? 'System Online' : 'System Offline'}
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Stats Cards */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <div className="bg-white rounded-xl shadow-lg p-6 border-l-4 border-blue-500">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600">Pending Review</p>
                <p className="text-3xl font-bold text-gray-900 mt-2">{pendingCount}</p>
              </div>
              <div className="bg-blue-100 rounded-full p-3">
                <span className="text-2xl">⏸️</span>
              </div>
            </div>
            {pendingCount > 0 && (
              <button
                onClick={() => navigate('/review')}
                className="mt-4 text-sm text-blue-600 hover:text-blue-700 font-medium"
              >
                Review Now →
              </button>
            )}
          </div>

          <div className="bg-white rounded-xl shadow-lg p-6 border-l-4 border-green-500">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600">Total Processed</p>
                <p className="text-3xl font-bold text-gray-900 mt-2">
                  {recentInvoices.length > 0 ? recentInvoices.length + pendingCount : '0'}
                </p>
              </div>
              <div className="bg-green-100 rounded-full p-3">
                <span className="text-2xl">📊</span>
              </div>
            </div>
          </div>

          <div className="bg-white rounded-xl shadow-lg p-6 border-l-4 border-purple-500">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600">Workflow Stages</p>
                <p className="text-3xl font-bold text-gray-900 mt-2">12</p>
              </div>
              <div className="bg-purple-100 rounded-full p-3">
                <span className="text-2xl">🔄</span>
              </div>
            </div>
          </div>
        </div>

        {/* Action Buttons */}
        <div className="bg-white rounded-xl shadow-lg p-6 mb-8">
          <div className="flex flex-wrap gap-4">
            <button
              onClick={() => setShowCreateModal(true)}
              className="flex items-center gap-2 px-6 py-3 bg-gradient-to-r from-blue-600 to-blue-700 text-white rounded-lg font-semibold hover:from-blue-700 hover:to-blue-800 transition-all shadow-md hover:shadow-lg"
            >
              <span className="text-xl">➕</span>
              Create New Invoice
            </button>
            <button
              onClick={() => navigate('/review')}
              className="flex items-center gap-2 px-6 py-3 bg-gradient-to-r from-yellow-500 to-yellow-600 text-white rounded-lg font-semibold hover:from-yellow-600 hover:to-yellow-700 transition-all shadow-md hover:shadow-lg"
            >
              <span className="text-xl">👤</span>
              Human Review ({pendingCount})
            </button>
          </div>
        </div>

        {/* Recent Invoices */}
        {recentInvoices.length > 0 && (
          <div className="mb-8">
            <div className="flex justify-between items-center mb-4">
              <h2 className="text-2xl font-bold text-gray-900">Recent Invoices</h2>
              <button
                onClick={() => navigate('/review')}
                className="text-blue-600 hover:text-blue-700 font-medium"
              >
                View All →
              </button>
            </div>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {recentInvoices.map((invoice) => (
                <InvoiceCard key={invoice.checkpoint_id} invoice={invoice} />
              ))}
            </div>
          </div>
        )}

        {/* Workflow Visualization */}
        <div className="bg-white rounded-xl shadow-lg p-6">
          <h2 className="text-2xl font-bold text-gray-900 mb-6">Workflow Stages</h2>
          <WorkflowVisualization />
        </div>

        {/* Features Grid */}
        <div className="mt-8 grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="bg-gradient-to-br from-blue-50 to-blue-100 rounded-xl p-6 border border-blue-200">
            <div className="text-3xl mb-3">🔧</div>
            <h3 className="font-bold text-lg mb-2 text-gray-900">MCP Integration</h3>
            <p className="text-gray-700 text-sm">
              Seamlessly integrated with COMMON and ATLAS MCP servers for ability execution
            </p>
          </div>
          <div className="bg-gradient-to-br from-purple-50 to-purple-100 rounded-xl p-6 border border-purple-200">
            <div className="text-3xl mb-3">🎯</div>
            <h3 className="font-bold text-lg mb-2 text-gray-900">Bigtool Selection</h3>
            <p className="text-gray-700 text-sm">
              Dynamic tool selection for OCR, enrichment, and ERP connectors
            </p>
          </div>
          <div className="bg-gradient-to-br from-yellow-50 to-yellow-100 rounded-xl p-6 border border-yellow-200">
            <div className="text-3xl mb-3">⏸️</div>
            <h3 className="font-bold text-lg mb-2 text-gray-900">HITL Checkpoints</h3>
            <p className="text-gray-700 text-sm">
              Pause workflow for human review and resume after decision
            </p>
          </div>
        </div>
      </div>

      {/* Create Invoice Modal */}
      {showCreateModal && (
        <CreateInvoiceModal
          onClose={() => setShowCreateModal(false)}
          onSuccess={handleInvoiceCreated}
        />
      )}
    </div>
  );
}

export default Dashboard;
