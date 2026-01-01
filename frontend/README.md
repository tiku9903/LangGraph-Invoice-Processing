# Invoice LangGraph HITL Frontend

React-based frontend for the Invoice Processing LangGraph workflow with Human-in-the-Loop (HITL) capabilities.

## Features

- 📊 **Dashboard**: View workflow stages and start demo runs
- 👤 **Human Review**: Review and approve/reject invoices that failed matching
- 📜 **Execution Logs**: View detailed execution history for each invoice
- 🎯 **Workflow Visualization**: See all 12 workflow stages

## Setup

1. Install dependencies:
```bash
npm install
```

2. Start development server:
```bash
npm run dev
```

3. Build for production:
```bash
npm run build
```

## Environment Variables

Create a `.env` file:
```
VITE_API_URL=http://localhost:8000
```

## Tech Stack

- React 18
- Vite
- Tailwind CSS
- Axios
- React Router

