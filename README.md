# Smart Home Control Platform

智能家居控制平台 - 前后端分离架构

## Tech Stack
- **Frontend**: Vue 3 + Vite + Element Plus + ECharts + WebSocket
- **Backend**: Python + FastAPI + SQLAlchemy + WebSocket
- **Database**: MySQL 8.0+

## Quick Start

### 1. Database
```bash
mysql -u root -p < sql/init.sql
```

### 2. Backend
```bash
cd backend
pip install -r requirements.txt
cp .env.example .env  # edit with your DB credentials
alembic upgrade head
python run.py
```

### 3. Frontend
```bash
cd frontend
npm install
npm run dev
```

Default admin account: `admin` / `admin123`
