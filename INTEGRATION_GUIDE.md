# Integration Guide - ERP Smart Assistant with Your System

## Overview

Hướng dẫn này giúp bạn tích hợp ERP Smart Assistant vào hệ thống ERP hiện tại của bạn.

---

## 1. Backend Integration (.NET)

### Installation

1. **Thêm NuGet packages** vào project của bạn:
```xml
<ItemGroup>
    <PackageReference Include="HttpClientFactory" Version="Latest" />
</ItemGroup>
```

2. **Copy ERPAssistantGateway.cs** vào project

3. **Configure Startup (Program.cs)**:
```csharp
// Add to builder.Services
builder.Services.AddERPAssistant(builder.Configuration);

// Add to appsettings.json
{
  "ERPAssistant": {
    "BaseUrl": "http://localhost:8000"
  }
}
```

4. **Use the controller**:
```csharp
[ApiController]
[Route("api/[controller]")]
public class AssistantController : ControllerBase
{
    private readonly ERPAssistantClient _client;

    public AssistantController(ERPAssistantClient client)
    {
        _client = client;
    }

    [HttpPost("ask")]
    public async Task<IActionResult> Ask([FromBody] ChatRequest request)
    {
        var response = await _client.ChatAsync(request.Question);
        return Ok(response);
    }
}
```

---

## 2. Frontend Integration (React/Angular)

### React Integration

**Install dependencies:**
```bash
npm install axios
```

**Import and use ChatWidget:**
```tsx
import ChatWidget from './ChatWidget';

function App() {
  return (
    <div>
      {/* Your ERP UI */}
      
      {/* Add Chat Widget */}
      <ChatWidget 
        apiUrl="http://your-erp-api.com" 
        title="ERP Assistant"
      />
    </div>
  );
}
```

### Angular Integration

**Install dependencies:**
```bash
npm install @angular/common @angular/forms
```

**Create service:**
```typescript
import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Injectable()
export class ERPAssistantService {
  constructor(private http: HttpClient) {}

  chat(question: string, topK = 5) {
    return this.http.post('/api/assistant/ask', {
      question,
      top_k: topK
    });
  }
}
```

---

## 3. Database Integration

### Connect to Existing Database

**If using PostgreSQL with pgvector:**

1. **Install pgvector extension**:
```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

2. **Create tables**:
```sql
CREATE TABLE erp_documents (
    id SERIAL PRIMARY KEY,
    content TEXT,
    embedding vector(384),
    source VARCHAR(255),
    legacy_name VARCHAR(255),
    erp_path VARCHAR(255),
    category VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX ON erp_documents USING ivfflat (embedding vector_cosine_ops);
```

3. **Update backend configuration** to use PostgreSQL instead of Qdrant

---

## 4. API Gateway Setup (Kong, AWS API Gateway)

### Kong Configuration

**kong.yml:**
```yaml
_format_version: "3.0"
services:
  - name: erp-assistant
    url: http://localhost:8000
    routes:
      - name: assistant-chat
        paths:
          - /api/chat
        methods:
          - POST
      - name: assistant-health
        paths:
          - /health
        methods:
          - GET
    plugins:
      - name: rate-limiting
        config:
          minute: 100
      - name: cors
```

---

## 5. Authentication & Authorization

### Add Security to Endpoints

**.NET Example:**
```csharp
[Authorize(Roles = "User")]
[HttpPost("ask")]
public async Task<IActionResult> Ask([FromBody] ChatRequest request)
{
    // Verify user has access to this data
    var userId = User.FindFirst(ClaimTypes.NameIdentifier)?.Value;
    
    var response = await _client.ChatAsync(request.Question);
    return Ok(response);
}
```

### API Key Authentication

**Add to FastAPI backend (src/api/main.py):**
```python
from fastapi.security import HTTPBearer, HTTPAuthCredentials

security = HTTPBearer()

@app.post("/api/chat")
async def chat(
    request: ChatRequest, 
    credentials: HTTPAuthCredentials = Depends(security)
):
    # Verify API key
    if credentials.credentials != "your-api-key":
        raise HTTPException(status_code=401, detail="Unauthorized")
    
    # Process request
    ...
```

---

## 6. Deployment Scenarios

### Scenario 1: Local Development
```bash
# Start Qdrant
docker run -d -p 6333:6333 qdrant/qdrant:latest

# Start API
cd backend/src
python -m uvicorn api.main:app --reload

# Start Frontend
cd frontend
npm run dev
```

### Scenario 2: Docker Compose (Recommended)
```bash
cd backend
docker-compose up -d
```

### Scenario 3: Kubernetes

**deployment.yaml:**
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: erp-assistant
spec:
  replicas: 2
  selector:
    matchLabels:
      app: erp-assistant
  template:
    metadata:
      labels:
        app: erp-assistant
    spec:
      containers:
      - name: api
        image: your-registry/erp-assistant:latest
        ports:
        - containerPort: 8000
        env:
        - name: GEMINI_API_KEY
          valueFrom:
            secretKeyRef:
              name: api-secrets
              key: gemini-key
        - name: QDRANT_HOST
          value: qdrant-service
      - name: qdrant
        image: qdrant/qdrant:latest
        ports:
        - containerPort: 6333
```

---

## 7. Custom Knowledge Base

### Add Your Own Documents

1. **Create markdown files** in `backend/src/data/sample_docs/`
2. **Run ingestion**:
```bash
curl -X POST http://localhost:8000/api/initialize \
  -H "Content-Type: application/json" \
  -d '{"force_reload": true}'
```

### Ingestion from External Sources

```python
# Custom ingestion script
from src.data.ingestion import DataIngestionPipeline
from src.ai_engine.rag_engine import RAGEngine

pipeline = DataIngestionPipeline("docs_path")
documents = pipeline.load_markdown_files()

# Add custom processing
for doc in documents:
    doc['category'] = classify_document(doc['content'])

rag_engine.add_documents(documents)
```

---

## 8. Monitoring & Logging

### Enable Logging

**backend/.env:**
```ini
DEBUG=true
LOG_LEVEL=INFO
```

**Monitoring endpoints:**
```bash
# Health check
curl http://localhost:8000/health

# System info
curl http://localhost:8000/api/info

# Check Qdrant status
curl http://localhost:6333/health
```

### Prometheus Integration (Optional)

```python
from prometheus_client import Counter, Histogram
import time

chat_requests = Counter('chat_requests_total', 'Total chat requests')
chat_duration = Histogram('chat_duration_seconds', 'Chat response duration')

@app.post("/api/chat")
async def chat(request: ChatRequest):
    chat_requests.inc()
    start = time.time()
    
    # Process request
    result = rag_engine.query(request.question)
    
    chat_duration.observe(time.time() - start)
    return result
```

---

## 9. Performance Optimization

### Caching

```python
from functools import lru_cache

@lru_cache(maxsize=128)
def get_embedding(text: str):
    return embedding_service.embed_text(text)
```

### Batch Processing

```python
# For bulk document ingestion
documents = pipeline.load_markdown_files()

# Process in batches
batch_size = 100
for i in range(0, len(documents), batch_size):
    batch = documents[i:i+batch_size]
    rag_engine.add_documents(batch)
```

### Database Indexing

```sql
-- Create index for faster searches
CREATE INDEX idx_content_search 
ON erp_documents USING GIN(to_tsvector('english', content));
```

---

## 10. Testing

### Manual Testing
```bash
# Test health
curl http://localhost:8000/health

# Test chat
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Làm sao để xuất hóa đơn?",
    "top_k": 5
  }'
```

### Automated Testing

```python
# test_integration.py
import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_chat_endpoint():
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post("/api/chat", json={
            "question": "How to export invoice?",
            "top_k": 5
        })
        assert response.status_code == 200
        assert "answer" in response.json()
```

---

## 11. Troubleshooting

### Common Issues

**API returns 503 - Service Unavailable:**
```bash
# Check if system is initialized
curl http://localhost:8000/health

# Reinitialize
curl -X POST http://localhost:8000/api/initialize \
  -H "Content-Type: application/json" \
  -d '{"force_reload": true}'
```

**CORS errors:**
```python
# Already configured in main.py, but if needed:
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**Slow response times:**
- Check Qdrant vector database performance
- Ensure embedding model is cached
- Verify network latency to API

---

## 12. Support & Resources

- **Documentation:** /backend/README.md
- **API Docs:** http://localhost:8000/docs
- **Issues:** GitHub Issues
- **Discussions:** GitHub Discussions

---

**Ready to integrate? Start with Step 1! 🚀**
