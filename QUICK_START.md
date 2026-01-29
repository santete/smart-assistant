# 🚀 QUICK START GUIDE

**Bắt đầu sử dụng ERP Smart Assistant trong 5 phút!**

---

## Prerequisites

- Python 3.9+ hoặc Docker
- Gemini API Key (miễn phí): https://ai.google.dev
- 10 phút thời gian setup

---

## ⚡ Quick Start (5 minutes)

### Step 1: Get Gemini API Key (2 min)
1. Truy cập: https://ai.google.dev
2. Click "Get API Key"
3. Copy API key

### Step 2: Setup Backend (2 min)

**Windows:**
```bash
cd backend
# Edit .env file and add your Gemini API key
start.bat
```

**Linux/Mac:**
```bash
cd backend
# Edit .env file and add your Gemini API key
chmod +x start.sh
./start.sh
```

**Docker (Recommended):**
```bash
cd backend
# Create .env file with GEMINI_API_KEY
docker-compose up -d

# Check status
curl http://localhost:8000/health
```

### Step 3: Test API (1 min)

```bash
# Test the API
python test_assistant.py

# Or manual test
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Làm sao để xuất hóa đơn?",
    "top_k": 5
  }'
```

### Step 4: View API Documentation

Open browser: http://localhost:8000/docs

---

## 🔗 Integration Points

### For .NET Developers
Copy `ERPAssistantGateway.cs` into your project - handles all API calls

### For React Developers
Import `ChatWidget.tsx` - ready-to-use chat component with styling

### For Other Platforms
Use REST API endpoints directly (full documentation at `/docs`)

---

## 📋 What You Get

✅ **AI Chat Engine** - Powered by Gemini  
✅ **Vector Search** - Semantic understanding of user queries  
✅ **Legacy-to-New Mapping** - Guidance from old system to new  
✅ **REST API** - Easy integration  
✅ **React Widget** - Beautiful UI component  
✅ **Docker Support** - One-command deployment  

---

## 🧪 Sample Queries (Try These!)

```json
{
  "question": "Làm sao để xuất hóa đơn như bên tool cũ?"
}

{
  "question": "Báo cáo tồn kho ở đâu?"
}

{
  "question": "Tôi muốn tạo phiếu chi trong hệ thống mới"
}

{
  "question": "Nhập kho không hoạt động, giải pháp là gì?"
}
```

---

## 📚 Documentation

| Document | Purpose |
|----------|---------|
| [README.md](backend/README.md) | Complete setup & configuration |
| [INTEGRATION_GUIDE.md](INTEGRATION_GUIDE.md) | Integration with your ERP |
| [API Docs](http://localhost:8000/docs) | Interactive API documentation |
| [Architect](smart-erp-assistant-architect.md) | System design & architecture |

---

## ⚠️ Troubleshooting

### "Connection refused"
```bash
# Qdrant not running? Start it:
docker run -d -p 6333:6333 qdrant/qdrant:latest
```

### "Invalid API key"
- Check Gemini key in `.env`
- Visit https://ai.google.dev to verify

### "Port 8000 already in use"
```bash
# Use different port:
python -m uvicorn src.api.main:app --port 8001
```

---

## 🎯 Next Steps

1. ✅ **Done:** Backend setup
2. ⏭️ **Next:** Add custom documents to knowledge base
3. ⏭️ **Then:** Integrate React widget into your UI
4. ⏭️ **Finally:** Deploy to production

---

## 🤝 Need Help?

- Check documentation at `backend/README.md`
- Review `INTEGRATION_GUIDE.md` for your use case
- Run test suite: `python test_assistant.py`
- View API docs: http://localhost:8000/docs

---

**You're all set! 🎉**

Happy building! 🚀
