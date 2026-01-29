# 📦 Project Structure & Components Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         USERS                                │
└────────────────────┬────────────────────────────────────────┘
                     │
        ┌────────────┼────────────┐
        │            │            │
    ┌───▼─────┐ ┌───▼─────┐ ┌───▼─────┐
    │  React  │ │ Angular │ │  .NET   │
    │ Widget  │ │ Service │ │ Gateway │
    └───┬─────┘ └────┬────┘ └────┬────┘
        │            │           │
        └────────────┼───────────┘
                     │ HTTP/REST
        ┌────────────▼────────────┐
        │  FastAPI Backend (Python)
        │  ┌───────────────────────┐
        │  │  RAG Engine           │
        │  │  - LLM: Gemini        │
        │  │  - Search: Vector DB  │
        │  │  - Context Builder    │
        │  └───────────────────────┘
        └────────────┬────────────┘
                     │ gRPC/HTTP
        ┌────────────▼────────────┐
        │  Qdrant Vector DB       │
        │  (Stores embeddings)    │
        └────────────────────────┘
```

---

## 📁 Complete File Structure

```
smart-assistant/
│
├── 📄 QUICK_START.md              ← Start here!
├── 📄 INTEGRATION_GUIDE.md         ← Integration recipes
├── 📄 smart-erp-assistant-architect.md
│
├── backend/                        ← Python FastAPI
│   ├── README.md                  ← Full documentation
│   ├── requirements.txt           ← Dependencies
│   │
│   ├── .env.example               ← Config template
│   ├── .env                       ← (your local config)
│   │
│   ├── src/
│   │   ├── config.py              ← Configuration
│   │   │
│   │   ├── ai_engine/
│   │   │   ├── __init__.py
│   │   │   ├── vector_db.py       ← Qdrant client
│   │   │   ├── embedding.py       ← Embedding service
│   │   │   └── rag_engine.py      ← RAG orchestration
│   │   │
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   └── main.py            ← FastAPI app & endpoints
│   │   │
│   │   └── data/
│   │       ├── __init__.py
│   │       ├── ingestion.py       ← Document loader
│   │       └── sample_docs/
│   │           ├── legacy_docs.md ← Old system docs
│   │           ├── erp_docs.md    ← New system docs
│   │           └── mapping.md     ← Legacy-to-new mapping
│   │
│   ├── Dockerfile                 ← Container config
│   ├── docker-compose.yml         ← Docker orchestration
│   │
│   ├── start.bat                  ← Windows launcher
│   ├── start.sh                   ← Linux/Mac launcher
│   │
│   ├── ERPAssistantGateway.cs     ← .NET client
│   └── test_assistant.py          ← Test suite
│
├── frontend/                       ← React Components
│   ├── package.json
│   ├── ChatWidget.tsx             ← Chat UI component
│   ├── ChatWidget.css             ← Styling
│   └── App.tsx                    ← Sample integration
│
└── skill/                          ← Documentation
    ├── skill_bridge_comparison.md
    ├── skill_contextual_overlay_design.md
    ├── skill_instruction_generator.md
    ├── skill_interactive_guide_flow.md
    ├── skill_troubleshooting_knowledge.md
    └── skill_vector_data_structuring.md
```

---

## 🔧 Key Components Explained

### 1. **Vector Database (Qdrant)**

**Role:** Store embeddings and document metadata

**Key Features:**
- Stores embeddings in PostgreSQL-like way
- Fast semantic search with COSINE distance
- Metadata filtering capability
- REST API for management

**Data Structure:**
```jsonl
{
  "id": 1,
  "vector": [0.123, 0.456, ...],  // 384-dimensional
  "payload": {
    "content": "...",
    "source": "erp_docs",
    "legacy_name": "Export Invoice",
    "erp_path": "/finance/sales-invoices",
    "category": "finance",
    "version": "1.0"
  }
}
```

---

### 2. **Embedding Service**

**Model:** `sentence-transformers/bge-m3`

**What it does:**
- Converts text to 384-dimensional vectors
- Multilingual support (English, Vietnamese, etc.)
- Fast inference
- GPU-accelerated

**Example:**
```python
embedding = embedding_service.embed_text("Làm sao để xuất hóa đơn?")
# Returns: [0.123, -0.456, ..., 0.789]  # 384 values
```

---

### 3. **RAG Engine**

**Components:**
1. **Retrieval:** Search vector DB for relevant documents
2. **Context Building:** Combine top-K documents into prompt
3. **Generation:** Use Gemini LLM to generate response

**Workflow:**
```
User Question
    ↓
Embed Question (384 dims)
    ↓
Vector Search (Find top-5 docs)
    ↓
Build Context from Results
    ↓
Prompt LLM with Context + Question
    ↓
Parse & Return Response + Sources
```

---

### 4. **FastAPI Application**

**Main Endpoints:**

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/health` | GET | Health check |
| `/api/info` | GET | System information |
| `/api/chat` | POST | Main chat endpoint |
| `/api/initialize` | POST | Reinitialize system |
| `/docs` | GET | Interactive documentation |

**Example Request:**
```json
POST /api/chat
{
  "question": "Làm sao để xuất hóa đơn?",
  "top_k": 5,
  "score_threshold": 0.5
}
```

**Example Response:**
```json
{
  "answer": "Chào bạn! Tính năng bạn cần nằm ở /finance/sales-invoices. Bước thực hiện: 1. Vào Finance → 2. Chọn Sales Invoices → 3. Export...",
  "sources": [
    {
      "id": 0,
      "score": 0.93,
      "payload": {
        "content": "...",
        "legacy_name": "Export Invoice",
        "erp_path": "/finance/sales-invoices"
      }
    }
  ],
  "question": "Làm sao để xuất hóa đơn?"
}
```

---

### 5. **Data Ingestion Pipeline**

**Process:**
1. Load markdown files from `sample_docs/`
2. Split by headers (### markers)
3. Extract metadata (legacy_name, erp_path, etc.)
4. Generate embeddings
5. Store in vector DB

**Supported Formats:**
- Markdown files (.md)
- Structured with headers and metadata
- Supports any number of documents

---

### 6. **.NET Gateway API**

**Purpose:** Bridge between ERP (.NET) and Python AI

**Features:**
- Type-safe C# client
- Auto retry logic
- Error handling
- Dependency injection support

**Usage:**
```csharp
var response = await _client.ChatAsync(
    "Làm sao để xuất hóa đơn?", 
    topK: 5
);
```

---

### 7. **React Chat Widget**

**Features:**
- Floating widget with toggle
- Real-time chat interface
- Source attribution
- Typing indicators
- Mobile responsive
- Styling included

**Integration:**
```tsx
<ChatWidget 
  apiUrl="http://your-api.com"
  title="ERP Assistant"
  placeholder="Ask me..."
/>
```

---

## 🔄 Data Flow Diagram

```
1. USER QUERY
   └─> "Làm sao để xuất hóa đơn?"

2. EMBEDDING
   └─> EmbeddingService.embed_text()
   └─> Returns: 384-dim vector

3. VECTOR SEARCH
   └─> VectorDB.search(query_vector, top_k=5)
   └─> Returns: Similar documents + scores

4. CONTEXT BUILDING
   └─> Combine top-K documents
   └─> Format as prompt context

5. LLM GENERATION
   └─> ChatGoogleGenerativeAI.invoke()
   └─> Receives: context + question
   └─> Returns: natural language answer

6. RESPONSE
   └─> {
         "answer": "Tính năng ở /finance/sales-invoices...",
         "sources": [...]
       }

7. UI DISPLAY
   └─> ChatWidget renders answer
   └─> Shows source attribution
   └─> Allows follow-up questions
```

---

## 🔐 Security Architecture

```
┌─────────────┐
│ User/Client │
│   (Browser) │
└──────┬──────┘
       │ HTTPS (TLS 1.3)
┌──────▼──────────────┐
│ FastAPI Gateway     │
│ - Rate limiting     │
│ - CORS validation   │
│ - Authentication    │
└──────┬──────────────┘
       │ Internal Network
┌──────▼──────────────┐
│ Vector DB (Qdrant)  │
│ - API Key auth      │
│ - Data at rest      │
└─────────────────────┘

LLM API Calls:
- Uses Google Generative AI SDK
- API key stored in .env
- No user data sent to LLM
```

---

## 📊 Performance Characteristics

| Metric | Typical Value | Notes |
|--------|---------------|-------|
| Embedding Gen | ~50ms | Per query |
| Vector Search | ~10ms | K=5 |
| LLM Response | 2-5s | Network dependent |
| **Total Response** | **2-6 seconds** | End-to-end |
| Concurrent Users | ~100/instance | Can scale horizontally |
| Memory Usage | ~2GB | Python + Model + Cache |

---

## 🚀 Deployment Options

### Development
```bash
cd backend/src
python -m uvicorn api.main:app --reload
```

### Production - Docker
```bash
docker-compose up -d
```

### Production - Kubernetes
```yaml
kubectl apply -f deployment.yaml
kubectl scale deployment erp-assistant --replicas=3
```

### Production - Cloud
- AWS: ECS/EKS
- Azure: ACI/AKS
- GCP: Cloud Run/GKE

---

## 📚 Configuration Reference

**File:** `.env`

```ini
# Required
GEMINI_API_KEY=google-api-key-here

# Vector Database
QDRANT_HOST=localhost
QDRANT_PORT=6333

# API Settings
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=false

# Model Settings
EMBEDDING_MODEL=sentence-transformers/bge-m3
LLM_MODEL=gemini-pro
LLM_TEMPERATURE=0.7
```

---

## 🧪 Testing Architecture

```
Test Suite (test_assistant.py)
├─ Health Checks
├─ API Response Validation
├─ Vietnamese Support
├─ Source Attribution
├─ System Initialize
└─ Performance Benchmarks
```

**Run tests:**
```bash
python test_assistant.py
# or custom URL
python test_assistant.py http://custom-api.com
```

---

## 🔗 Integration Points

### For Backend Teams (.NET)
- Copy `ERPAssistantGateway.cs`
- Use `ERPAssistantClient` class
- Inject via DI container
- Handle exceptions gracefully

### For Frontend Teams (React/Angular)
- Import `ChatWidget` component
- Configure API URL
- Add CORS configuration
- Style via CSS variables

### For DevOps Teams
- Use `docker-compose.yml` for local dev
- Use `Dockerfile` for production
- Set environment variables
- Monitor health endpoints

### For Data Teams
- Add documents to `sample_docs/`
- Trigger reinitialization
- Monitor vector DB size
- Analyze embeddings quality

---

## 📖 Documentation Map

| Document | Target Audience | Contains |
|----------|-----------------|----------|
| QUICK_START.md | Everyone | 5-min setup guide |
| backend/README.md | Developers | Full technical docs |
| INTEGRATION_GUIDE.md | Integration Engineers | How to integrate |
| smart-erp-assistant-architect.md | Architects | System design |
| This file | All | Overview & reference |

---

## 🎯 Next Improvements

Potential enhancements:

- [ ] Caching layer (Redis)
- [ ] Document versioning
- [ ] Multi-language support config
- [ ] Analytics & metrics
- [ ] A/B testing framework
- [ ] Fine-tuning capabilities
- [ ] Knowledge graph integration
- [ ] Real-time document updates
- [ ] WebSocket for streaming
- [ ] Multi-turn conversation context

---

## 💡 Best Practices

**For Deployment:**
- Use environment variables for secrets
- Enable HTTPS in production
- Use load balancer for scaling
- Monitor vector DB size
- Regular backups of embeddings

**For Development:**
- Use `.env.example` as template
- Never commit `.env` file
- Test with sample data first
- Use version control for documents
- Run test suite regularly

**For Operations:**
- Monitor API response times
- Track embedding cache hits
- Analyze user queries
- Update documents regularly
- Create usage dashboards

---

**Ready to build? Start with [QUICK_START.md](QUICK_START.md)!**
