// frontend/src/components/WorkflowVisualization.jsx

const WORKFLOW_STAGES = [
  { id: 'INTAKE', name: 'Intake', icon: '📥', color: 'bg-blue-500', description: 'Accept invoice payload' },
  { id: 'UNDERSTAND', name: 'Understand', icon: '🧠', color: 'bg-purple-500', description: 'OCR extract, parse line items' },
  { id: 'PREPARE', name: 'Prepare', icon: '🛠️', color: 'bg-indigo-500', description: 'Normalize vendor, enrich data' },
  { id: 'RETRIEVE', name: 'Retrieve', icon: '📚', color: 'bg-teal-500', description: 'Fetch PO, GRN, history' },
  { id: 'MATCH_TWO_WAY', name: 'Match', icon: '⚖️', color: 'bg-orange-500', description: 'Compute match score' },
  { id: 'CHECKPOINT_HITL', name: 'HITL', icon: '⏸️', color: 'bg-yellow-500', description: 'Human review checkpoint' },
  { id: 'RECONCILE', name: 'Reconcile', icon: '🟦', color: 'bg-cyan-500', description: 'Build accounting entries' },
  { id: 'APPROVE', name: 'Approve', icon: '🔄', color: 'bg-pink-500', description: 'Apply approval policy' },
  { id: 'POST', name: 'Post', icon: '🏃', color: 'bg-green-500', description: 'Post to ERP, schedule payment' },
  { id: 'NOTIFY', name: 'Notify', icon: '📧', color: 'bg-blue-400', description: 'Notify vendor and team' },
  { id: 'COMPLETE', name: 'Complete', icon: '✅', color: 'bg-emerald-500', description: 'Output final payload' },
];

function WorkflowVisualization() {
  return (
    <div className="overflow-x-auto">
      <div className="flex gap-3 min-w-max pb-4">
        {WORKFLOW_STAGES.map((stage, index) => (
          <div key={stage.id} className="flex items-center">
            <div className="flex flex-col items-center min-w-[140px]">
              <div className={`${stage.color} rounded-full w-16 h-16 flex items-center justify-center text-2xl shadow-lg mb-2 transform hover:scale-110 transition-transform`}>
                {stage.icon}
              </div>
              <h4 className="font-bold text-sm text-gray-900 mb-1">{stage.name}</h4>
              <p className="text-xs text-gray-600 text-center px-2">{stage.description}</p>
              <span className="text-xs text-gray-400 mt-1">Stage {index + 1}</span>
            </div>
            {index < WORKFLOW_STAGES.length - 1 && (
              <div className="flex items-center mx-2">
                <div className="w-8 h-0.5 bg-gray-300"></div>
                <div className="w-0 h-0 border-t-4 border-t-transparent border-l-4 border-l-gray-400 border-b-4 border-b-transparent"></div>
              </div>
            )}
          </div>
        ))}
      </div>
      
      {/* Conditional Flow Note */}
      <div className="mt-6 p-4 bg-yellow-50 border border-yellow-200 rounded-lg">
        <p className="text-sm text-yellow-800">
          <strong>Note:</strong> After Match stage, workflow routes to HITL Checkpoint if match score &lt; 85%, 
          otherwise proceeds directly to Reconcile stage.
        </p>
      </div>
    </div>
  );
}

export default WorkflowVisualization;

