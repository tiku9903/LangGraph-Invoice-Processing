// frontend/src/pages/ReviewInvoice.jsx
import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { getPendingCheckpoints, submitDecision } from '../api';

function ReviewInvoice() {
  const [checkpoints, setCheckpoints] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedCheckpoint, setSelectedCheckpoint] = useState(null);
  const [reviewerId, setReviewerId] = useState('human_reviewer');
  const [notes, setNotes] = useState('');
  const [submitting, setSubmitting] = useState(false);
  const navigate = useNavigate();

  useEffect(() => {
    loadCheckpoints();
    // Refresh every 5 seconds
    const interval = setInterval(loadCheckpoints, 5000);
    return () => clearInterval(interval);
  }, []);

  const loadCheckpoints = async () => {
    try {
      const data = await getPendingCheckpoints();
      setCheckpoints(data);
      setLoading(false);
    } catch (error) {
      console.error('Failed to load checkpoints:', error);
      setLoading(false);
    }
  };

  const handleDecision = async (checkpointId, decision) => {
    if (!window.confirm(`Are you sure you want to ${decision === 'ACCEPT' ? 'approve' : 'reject'} this invoice?`)) {
      return;
    }

    setSubmitting(true);
    try {
      await submitDecision(checkpointId, decision, reviewerId, notes || `${decision} via UI`);
      await loadCheckpoints();
      setSelectedCheckpoint(null);
      setNotes('');
      alert(`Invoice ${decision === 'ACCEPT' ? 'approved' : 'rejected'} successfully!`);
    } catch (error) {
      console.error('Failed to submit decision:', error);
      alert('Failed to submit decision. Please try again.');
    } finally {
      setSubmitting(false);
    }
  };

  const formatDate = (dateString) => {
    if (!dateString) return 'N/A';
    return new Date(dateString).toLocaleString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    });
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading invoices...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100">
      {/* Header */}
      <div className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex justify-between items-center">
            <div>
              <h1 className="text-3xl font-bold text-gray-900">
                Human-in-the-Loop Review
              </h1>
              <p className="text-gray-600 mt-1">
                Review and approve/reject invoices that failed matching criteria
              </p>
            </div>
            <button
              onClick={() => navigate('/')}
              className="px-4 py-2 text-gray-700 hover:text-gray-900 font-medium"
            >
              ← Back to Dashboard
            </button>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {checkpoints.length === 0 ? (
          <div className="bg-white rounded-xl shadow-lg p-12 text-center">
            <div className="text-6xl mb-4">🎉</div>
            <h2 className="text-2xl font-bold text-gray-900 mb-2">
              No Pending Invoices
            </h2>
            <p className="text-gray-600 mb-6">
              All invoices have been processed. Create a new invoice to start processing.
            </p>
            <button
              onClick={() => navigate('/')}
              className="inline-flex items-center gap-2 px-6 py-3 bg-gradient-to-r from-blue-600 to-blue-700 text-white rounded-lg font-semibold hover:from-blue-700 hover:to-blue-800 transition-all shadow-md hover:shadow-lg"
            >
              Go to Dashboard
            </button>
          </div>
        ) : (
          <div className="space-y-6">
            {checkpoints.map((checkpoint) => (
              <div
                key={checkpoint.checkpoint_id}
                className="bg-white rounded-xl shadow-lg p-6 border border-gray-200 hover:shadow-xl transition-shadow"
              >
                <div className="flex justify-between items-start mb-6">
                  <div>
                    <div className="flex items-center gap-3 mb-2">
                      <h2 className="text-2xl font-bold text-gray-900">
                        Invoice {checkpoint.invoice_id}
                      </h2>
                      <span className="px-3 py-1 bg-yellow-100 text-yellow-800 rounded-full text-xs font-semibold border border-yellow-200">
                        PENDING REVIEW
                      </span>
                    </div>
                    <p className="text-sm text-gray-500">
                      Created: {formatDate(checkpoint.created_at)}
                    </p>
                  </div>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
                  <div className="bg-gradient-to-br from-blue-50 to-blue-100 rounded-lg p-4 border border-blue-200">
                    <p className="text-sm font-medium text-blue-700 mb-1">Vendor</p>
                    <p className="text-lg font-bold text-blue-900">
                      {checkpoint.vendor_name}
                    </p>
                  </div>
                  <div className="bg-gradient-to-br from-green-50 to-green-100 rounded-lg p-4 border border-green-200">
                    <p className="text-sm font-medium text-green-700 mb-1">Amount</p>
                    <p className="text-lg font-bold text-green-900">
                      ₹ {checkpoint.amount?.toLocaleString('en-IN') || '0.00'}
                    </p>
                  </div>
                  <div className={`rounded-lg p-4 border ${
                    checkpoint.match_score >= 85
                      ? 'bg-gradient-to-br from-green-50 to-green-100 border-green-200'
                      : 'bg-gradient-to-br from-red-50 to-red-100 border-red-200'
                  }`}>
                    <p className={`text-sm font-medium mb-1 ${
                      checkpoint.match_score >= 85 ? 'text-green-700' : 'text-red-700'
                    }`}>
                      Match Score
                    </p>
                    <p className={`text-lg font-bold ${
                      checkpoint.match_score >= 85 ? 'text-green-900' : 'text-red-900'
                    }`}>
                      {checkpoint.match_score || 'N/A'}%
                    </p>
                  </div>
                </div>

                <div className="mb-6">
                  <p className="text-sm font-semibold text-gray-700 mb-2">
                    Reason for Hold:
                  </p>
                  <div className="bg-red-50 border-l-4 border-red-400 rounded-lg p-4">
                    <p className="text-red-800 font-medium">{checkpoint.reason_for_hold}</p>
                  </div>
                </div>

                {/* Execution History */}
                {checkpoint.history && checkpoint.history.length > 0 && (
                  <div className="mb-6">
                    <p className="text-sm font-semibold text-gray-700 mb-2">
                      Execution History:
                    </p>
                    <div className="bg-gray-50 rounded-lg p-4 max-h-64 overflow-y-auto border border-gray-200">
                      <ul className="space-y-2">
                        {checkpoint.history.map((entry, idx) => (
                          <li key={idx} className="text-sm text-gray-700 font-mono flex items-start gap-2">
                            <span className="text-gray-400 mt-1">•</span>
                            <span className="flex-1">{entry}</span>
                          </li>
                        ))}
                      </ul>
                    </div>
                  </div>
                )}

                {/* Action Buttons */}
                <div className="flex gap-4 pt-4 border-t border-gray-200">
                  <button
                    onClick={() => handleDecision(checkpoint.checkpoint_id, 'ACCEPT')}
                    disabled={submitting}
                    className="flex-1 flex items-center justify-center gap-2 px-6 py-4 bg-gradient-to-r from-green-600 to-green-700 text-white rounded-lg font-semibold hover:from-green-700 hover:to-green-800 disabled:opacity-50 disabled:cursor-not-allowed transition-all shadow-md hover:shadow-lg"
                  >
                    <span className="text-xl">✅</span>
                    Approve & Resume Workflow
                  </button>
                  <button
                    onClick={() => handleDecision(checkpoint.checkpoint_id, 'REJECT')}
                    disabled={submitting}
                    className="flex-1 flex items-center justify-center gap-2 px-6 py-4 bg-gradient-to-r from-red-600 to-red-700 text-white rounded-lg font-semibold hover:from-red-700 hover:to-red-800 disabled:opacity-50 disabled:cursor-not-allowed transition-all shadow-md hover:shadow-lg"
                  >
                    <span className="text-xl">❌</span>
                    Reject & Terminate
                  </button>
                </div>

                {submitting && (
                  <div className="mt-4 text-center">
                    <div className="inline-flex items-center gap-2 text-blue-600">
                      <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-blue-600"></div>
                      <span className="text-sm font-medium">Processing decision...</span>
                    </div>
                  </div>
                )}
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

export default ReviewInvoice;
