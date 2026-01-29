# ERP Smart Assistant - AI-Powered Migration Guide

Một AI Assistant hỗ trợ người dùng chuyển đổi từ hệ thống ERP cũ sang hệ thống ERP mới, sử dụng công nghệ **Retrieval-Augmented Generation (RAG)** và **Gemini AI**.

## 📋 Mục lục
- [Tính năng chính](#tính-năng-chính)
- [Yêu cầu hệ thống](#yêu-cầu-hệ-thống)
- [Cài đặt nhanh](#cài-đặt-nhanh)
- [Cấu hình](#cấu-hình)
- [Chạy hệ thống](#chạy-hệ-thống)
- [API Documentation](#api-documentation)
- [Cấu trúc Project](#cấu-trúc-project)
- [Troubleshooting](#troubleshooting)

---

## ✨ Tính năng chính

✅ **RAG-based AI Assistant** - Trả lời câu hỏi dựa trên kiến thức của hệ thống  
✅ **Legacy to ERP Mapping** - Tương ứu các tính năng cũ/mới  
✅ **Semantic Search** - Tìm kiếm theo ý nghĩa, không chỉ từ khóa  
✅ **Real-time Chat API** - API REST để tích hợp vào ERP  
✅ **Vector Database** - Qdrant cho quản lý tri thức  
✅ **Docker Support** - Dễ deploy trên production  

---

## 🖥️ Yêu cầu hệ thống

### Bắt buộc
- **Python 3.9+** (3.11 được khuyến nghị)
- **Gemini API Key** (miễn phí: https://ai.google.dev)
- **Qdrant Vector Database** (local hoặc Docker)
- **Node.js 16+** (nếu dùng frontend)

### Tùy chọn
- **Docker & Docker Compose** (để chạy container)
- **Git** (để clone project)

---

## 🚀 Cài đặt nhanh

### 1. Clone Project
```bash
cd d:\AI-First\ERP\smart-assistant
```

### 2. Setup Backend (Python)

#### Windows:
```bash
cd backend
start.bat
```

#### Linux/Mac:
```bash
cd backend
chmod +x start.sh
./start.sh
```

### 3. Sử dụng Docker (Recommend)

```bash
cd backend

# Copy .env example file
copy .env.example .env

# Edit .env và thêm Gemini API key
# Sau đó run:
docker-compose up -d
```

---

## ⚙️ Cấu hình

### Backend Configuration

**File:** `backend/.env`

```ini
# Gemini API Key (bắt buộc)
GEMINI_API_KEY=your-gemini-api-key-here

# Qdrant Configuration
QDRANT_HOST=localhost
QDRANT_PORT=6333

# API Configuration
DEBUG=false
```

### Lấy Gemini API Key

1. Truy cập: https://ai.google.dev
2. Click "Get API Key"
3. Create new API key hoặc sử dụng existing project
4. Copy API key vào `.env` file

### Qdrant Setup

#### Option 1: Local Installation
```bash
# Download từ: https://qdrant.tech/documentation/quick-start/

# Hoặc dùng Docker
docker run -d --name qdrant -p 6333:6333 -p 6334:6334 qdrant/qdrant:latest
```

#### Option 2: Docker Compose (Recommend)
```bash
cd backend
docker-compose up -d
```

Verificate Qdrant running:
```bash
curl http://localhost:6333/health
```

---

## 🏃 Chạy hệ thống

### Backend API Server

#### Development Mode:
```bash
cd backend/src
python -m uvicorn api.main:app --host 0.0.0.0 --port 8000 --reload
```

#### Production Mode:
```bash
cd backend/src
python -m uvicorn api.main:app --host 0.0.0.0 --port 8000 --workers 4
```

#### Kiểm tra Health Check:
```bash
curl http://localhost:8000/health
```

Output:
```json
{
  "status": "ok",
  "initialized": true,
  "api_version": "1.0.0"
}
```

### Frontend (Optional)

```bash
cd frontend
npm install
npm run dev
```

---

## 📚 API Documentation

### Base URL
```
http://localhost:8000
```

### Interactive Documentation
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

### Main Endpoints

#### 1. Chat Endpoint (Main)
```http
POST /api/chat
Content-Type: application/json

{
  "question": "Làm sao để xuất hóa đơn như bên tool cũ?",
  "top_k": 5,
  "score_threshold": 0.5
}
```

**Response:**
```json
{
  "answer": "Chào bạn! Tính năng bạn cần hiện nằm ở...",
  "sources": [
    {
      "id": 0,
      "score": 0.93,
      "payload": {
        "content": "...",
        "source": "erp_docs",
        "erp_path": "/finance/sales-invoices",
        "legacy_name": "Export Invoice"
      }
    }
  ],
  "question": "Làm sao để xuất hóa đơn như bên tool cũ?"
}
```

#### 2. Health Check
```http
GET /health
```

Response:
```json
{
  "status": "ok",
  "initialized": true,
  "api_version": "1.0.0"
}
```

#### 3. System Info
```http
GET /api/info
```

Response:
```json
{
  "system_name": "ERP Smart Assistant",
  "version": "1.0.0",
  "embedding_model": "sentence-transformers/bge-m3",
  "llm_model": "gemini-pro",
  "vector_db": "Qdrant",
  "collection_name": "erp_assistant"
}
```

#### 4. Initialize System
```http
POST /api/initialize
Content-Type: application/json

{
  "force_reload": false
}
```

---

## 📁 Cấu trúc Project

```
smart-assistant/
├── backend/                      # Python FastAPI Backend
│   ├── src/
│   │   ├── ai_engine/           # Core AI/ML logic
│   │   │   ├── vector_db.py     # Qdrant client
│   │   │   ├── embedding.py     # Embedding service
│   │   │   └── rag_engine.py    # RAG orchestration
│   │   ├── api/
│   │   │   └── main.py          # FastAPI app + endpoints
│   │   ├── data/
│   │   │   ├── ingestion.py     # Document ingestion
│   │   │   └── sample_docs/     # Sample data
│   │   │       ├── legacy_docs.md
│   │   │       ├── erp_docs.md
│   │   │       └── mapping.md
│   │   └── config.py            # Configuration
│   ├── requirements.txt          # Python dependencies
│   ├── Dockerfile              # Container definition
│   ├── docker-compose.yml      # Docker Compose setup
│   ├── start.bat               # Windows startup
│   ├── start.sh                # Linux/Mac startup
│   ├── .env.example            # Example env vars
│   └── README.md               # This file
│
├── frontend/                    # React/Angular Frontend (Optional)
│   └── ...
│
└── skill/                       # Documentation
    └── ...
```

---

## 🔧 Workflow Explanation

```
User Question
      ↓
Embedding (BGE-M3)
      ↓
Vector Search (Qdrant)
      ↓
Retrieve Top-K Documents
      ↓
Build Context
      ↓
LLM Prompt + Context (Gemini)
      ↓
Generate Response
      ↓
Return to User
```

---

## 🧠 Thêm Custom Data

### 1. Tạo Markdown File
Tạo file trong `backend/src/data/sample_docs/`:

```markdown
# My Custom Documentation

## Feature: Do Something
**Legacy Name:** Old Feature Name
**ERP Path:** `/finance/path/to/feature`
**Content:** 
Details about the feature...
```

### 2. Restart System
```bash
# Trigger data reload
curl -X POST http://localhost:8000/api/initialize \
  -H "Content-Type: application/json" \
  -d '{"force_reload": true}'
```

---

## 🧪 Testing

### Curl Examples

**Test Chat Endpoint:**
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Làm sao để tạo phiếu chi trong hệ thống mới?",
    "top_k": 5
  }'
```

**Test Health:**
```bash
curl http://localhost:8000/health
```

### Python Testing Script

```python
import requests

API_URL = "http://localhost:8000"

# Test chat
response = requests.post(f"{API_URL}/api/chat", json={
    "question": "Làm sao để xuất hóa đơn?",
    "top_k": 5
})

print(response.json())
```

---

## 🐛 Troubleshooting

### "Qdrant connection refused"
```bash
# Check if Qdrant is running
curl http://localhost:6333/health

# If not running, start it:
docker run -d --name qdrant -p 6333:6333 qdrant/qdrant:latest
```

### "Invalid GEMINI_API_KEY"
- Verify API key is correctly set in `.env`
- Check API key is active: https://ai.google.dev
- Ensure no extra spaces in `.env` file

### "Module not found" errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### "Port 8000 already in use"
```bash
# Use different port
python -m uvicorn api.main:app --port 8001
```

---

## 📖 Documentation

- **RAG Architecture:** See `smart-erp-assistant-architect.md`
- **Skill Guides:** See `skill/` folder for detailed implementations
- **API Docs:** See `http://localhost:8000/docs` (when running)

---

## 🚀 Deployment

### Docker Deployment
```bash
cd backend

# Build image
docker build -t erp-assistant:latest .

# Push to registry
docker tag erp-assistant:latest your-registry/erp-assistant:latest
docker push your-registry/erp-assistant:latest

# Run container
docker run -d \
  -e GEMINI_API_KEY=your-key \
  -e QDRANT_HOST=qdrant-server \
  -p 8000:8000 \
  your-registry/erp-assistant:latest
```

### Kubernetes (Optional)
```bash
# Scale replicas
kubectl scale deployment erp-assistant --replicas=3
```

---

## 📞 Support

- **Issues:** Report issues in GitHub
- **Questions:** Check documentation first
- **Contributions:** Submit PRs to improve system

---

## 📄 License

MIT License - Feel free to use for commercial projects

---

## 🎯 Next Steps

1. ✅ Setup backend (Done)
2. ⏭️ Create frontend chat widget
3. ⏭️ Integrate with ERP system (.NET Gateway)
4. ⏭️ Add more sample data
5. ⏭️ Deploy to production
6. ⏭️ Monitor and optimize

---

**Happy Migrating! 🚀**
