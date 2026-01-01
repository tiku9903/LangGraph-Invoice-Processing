// frontend/src/components/InvoiceCard.jsx
import { useNavigate } from 'react-router-dom';

function InvoiceCard({ invoice }) {
  const navigate = useNavigate();

  const getStatusColor = (status) => {
    switch (status) {
      case 'PENDING':
        return 'bg-yellow-100 text-yellow-800 border-yellow-200';
      case 'ACCEPTED':
        return 'bg-green-100 text-green-800 border-green-200';
      case 'REJECTED':
        return 'bg-red-100 text-red-800 border-red-200';
      default:
        return 'bg-gray-100 text-gray-800 border-gray-200';
    }
  };

  const formatDate = (dateString) => {
    if (!dateString) return 'N/A';
    return new Date(dateString).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric',
    });
  };

  return (
    <div
      onClick={() => navigate('/review')}
      className="bg-white rounded-lg shadow-md p-5 border border-gray-200 hover:shadow-lg transition-all cursor-pointer hover:border-blue-300"
    >
      <div className="flex justify-between items-start mb-3">
        <div>
          <h3 className="font-bold text-lg text-gray-900">{invoice.invoice_id}</h3>
          <p className="text-sm text-gray-500 mt-1">{formatDate(invoice.created_at)}</p>
        </div>
        <span className={`px-3 py-1 rounded-full text-xs font-semibold border ${getStatusColor(invoice.status)}`}>
          {invoice.status}
        </span>
      </div>

      <div className="space-y-2 mb-4">
        <div className="flex justify-between">
          <span className="text-sm text-gray-600">Vendor:</span>
          <span className="text-sm font-medium text-gray-900">{invoice.vendor_name}</span>
        </div>
        <div className="flex justify-between">
          <span className="text-sm text-gray-600">Amount:</span>
          <span className="text-sm font-bold text-gray-900">
            ₹ {invoice.amount?.toLocaleString('en-IN') || '0.00'}
          </span>
        </div>
        {invoice.match_score !== null && invoice.match_score !== undefined && (
          <div className="flex justify-between">
            <span className="text-sm text-gray-600">Match Score:</span>
            <span className={`text-sm font-semibold ${
              invoice.match_score >= 85 ? 'text-green-600' : 'text-red-600'
            }`}>
              {invoice.match_score}%
            </span>
          </div>
        )}
      </div>

      {invoice.reason_for_hold && (
        <div className="mt-3 pt-3 border-t border-gray-200">
          <p className="text-xs text-gray-600 mb-1">Reason:</p>
          <p className="text-xs text-red-700 font-medium">{invoice.reason_for_hold}</p>
        </div>
      )}

      <button
        onClick={(e) => {
          e.stopPropagation();
          navigate('/review');
        }}
        className="mt-4 w-full px-4 py-2 bg-blue-50 text-blue-700 rounded-lg text-sm font-medium hover:bg-blue-100 transition-colors"
      >
        Review →
      </button>
    </div>
  );
}

export default InvoiceCard;

