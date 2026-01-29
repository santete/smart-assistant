# 📋 Windows Local Deployment Checklist

**Triển khai ERP Smart Assistant trên Windows Local - Step by Step**

> ⏱️ **Thời gian:** ~15-20 phút  
> 💻 **OS:** Windows 10/11 (64-bit)  
> 🎯 **Kết quả:** Backend API + Frontend Widget chạy local

---

## ✅ PHẦN 1: CHUẨN BỊ (5 minutes)

### 1.1 Kiểm tra yêu cầu hệ thống
- [ ] Windows 10/11 (bất kỳ edition)
- [ ] Vinh dự có Internet connection
- [ ] RAM tối thiểu 4GB (khuyến nghị 8GB)
- [ ] Disk space tối thiểu 5GB

**Verify:**
```powershell
# Mở PowerShell và chạy:
systeminfo | findstr /C:"OS Name"
systeminfo | findstr /C:"System RAM"
```

### 1.2 Lấy Gemini API Key
- [ ] Truy cập: https://ai.google.dev
- [ ] Click "Get API Key" hoặc "Create API Key"
- [ ] Copy API key (ví dụ: `AIzaSyD...`)
- [ ] Giữ key này để bước sau

**Note:** Miễn phí, không cần credit card lúc đầu

### 1.3 Chuẩn bị thư mục project
- [ ] Mở Command Prompt hoặc PowerShell
- [ ] Điều hướng đến: `d:\AI-First\ERP\smart-assistant`

```powershell
cd d:\AI-First\ERP\smart-assistant
ls  # Verify thư mục tồn tại
```

---

## ✅ PHẦN 2: SETUP BACKEND PYTHON (7 minutes)

### 2.1 Kiểm tra Python
- [ ] Mở Command Prompt (cmd.exe)
- [ ] Kiểm tra Python version:

```cmd
python --version
```

**Expected:** Python 3.9 or higher (ví dụ: Python 3.11.5)

**Nếu không có Python:**
- Download từ: https://www.python.org/downloads/
- Chọn "Python 3.11.x" (latest stable)
- ⚠️ **QUAN TRỌNG:** Check "Add Python to PATH" khi install
- Restart Command Prompt sau khi install

### 2.2 Tạo .env file
- [ ] Mở `backend` folder: `cd backend`
- [ ] Xem file `.env.example`

```cmd
cd backend
type .env.example
```

- [ ] Tạo file `.env`:

```cmd
# Windows CMD
copy .env.example .env
# hoặc dùng PowerShell:
Copy-Item .env.example .env
```

- [ ] Mở file `.env` bằng text editor (Notepad, VS Code, etc.)
- [ ] **Điền Gemini API Key:**

```ini
GEMINI_API_KEY=AIzaSyD...  # Paste API key từ bước 1.2
DB_URL=http://localhost:6333
API_PORT=8000
ENVIRONMENT=development
```

**Save file** (Ctrl+S)

### 2.3 Kiểm tra requirements
- [ ] List dependencies:

```cmd
cd d:\AI-First\ERP\smart-assistant\backend
type requirements.txt
```

### 2.4 Chạy Backend
- [ ] Double-click file `start.bat`:

**Cách 1 (Dễ nhất):**
```
d:\AI-First\ERP\smart-assistant\backend\start.bat
```

**Cách 2 (Command Line):**
```cmd
cd d:\AI-First\ERP\smart-assistant\backend
start.bat
```

**Expected output:**
```
✓ Qdrant connecting...
✓ Database ready
✓ Initializing vector DB...
✓ Loading sample documents...
✓ Uvicorn running on: http://127.0.0.1:8000
```

- [ ] **Để lại cửa sổ này chạy** (không đóng!)

> **Troubleshoot:** Nếu error, xem [PHẦN 6](#%EF%B3%BF-ph%E1%BA%A7n-6-troubleshooting-khắc-phục-sự-cố)

---

## ✅ PHẦN 3: VERIFY BACKEND (2 minutes)

### 3.1 Kiểm tra health
- [ ] Mở cửa sổ Command Prompt/PowerShell mới
- [ ] Test health endpoint:

```powershell
# PowerShell:
Invoke-RestMethod -Uri "http://localhost:8000/health" | Format-List

# Hoặc dùng curl:
curl http://localhost:8000/health
```

**Expected response:**
```json
{
  "status": "ok",
  "message": "ERP Smart Assistant is running"
}
```

- [ ] ✅ Success? Tiếp tục bước 3.2

### 3.2 Kiểm tra API Info
- [ ] Test info endpoint:

```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/info" -Method Get | Format-List
```

**Expected:**
```json
{
  "name": "ERP Smart Assistant",
  "version": "1.0.0",
  "ready": true
}
```

- [ ] ✅ Success? Tiếp tục bước 3.3

### 3.3 Test Chat API
- [ ] Test chat endpoint:

```powershell
$body = @{
    question = "Làm sao để xuất hóa đơn?"
    top_k = 3
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/chat" `
  -Method Post `
  -ContentType "application/json" `
  -Body $body
```

**Expected:**
- Response với text answer
- Sources array không rỗng
- Status 200 OK

- [ ] ✅ Backend hoạt động!

### 3.4 Mở Swagger UI (Optional)
- [ ] Mở browser
- [ ] Truy cập: http://localhost:8000/docs
- [ ] Explore API endpoint (interactive)

---

## ✅ PHẦN 4: SETUP FRONTEND REACT (3 minutes)

### 4.1 Kiểm tra Node.js (Optional - nếu muốn chạy React dev)
- [ ] Check Node version:

```cmd
node --version
npm --version
```

**Expected:** Node 16+ / npm 8+

**Nếu không có:**
- Download: https://nodejs.org (LTS version)
- Install và restart Command Prompt

### 4.2 Setup React component (Cách 1: Direct Copy)
- [ ] Xem file React component:

```
frontend/ChatWidget.tsx
frontend/ChatWidget.css
```

**Cách sử dụng:**
```typescript
// Trong React app của bạn:
import ChatWidget from './ChatWidget';

export default function App() {
  return (
    <div>
      <YourComponent />
      <ChatWidget apiUrl="http://localhost:8000" />
    </div>
  );
}
```

### 4.3 Setup React component (Cách 2: DevServer)
```cmd
cd frontend
npm install
npm start
```

- [ ] Browser sẽ mở http://localhost:3000

---

## ✅ PHẦN 5: INTEGRATION CHECKS (2 minutes)

### 5.1 Test .NET Gateway (nếu bạn dùng .NET)
- [ ] Location: `gateway-net/ERPAssistantGateway/`
- [ ] Mở Visual Studio hoặc VS Code
- [ ] Open solution: `ERPAssistantGateway.sln`

**Trong Startup.cs hoặc Program.cs:**
```csharp
// Add services
services.AddERPAssistant(configuration);

// Use injection
public MyController(ERPAssistantClient assistantClient)
{
    _client = assistantClient;
}

// Use it
var response = await _client.ChatAsync(
    new ChatRequest { Question = "Làm sao để xuất hóa đơn?" }
);
```

- [ ] F5 để chạy
- [ ] API endpoint: http://localhost:5000/api/assistant/chat

---

## ✅ PHẦN 6: FINAL VERIFICATION (1 minute)

### 6.1 Checklist Cuối Cùng
```
✅ Python 3.9+ installed
✅ Gemini API Key in .env
✅ Qdrant running (port 6333)
✅ Backend running (port 8000)
✅ Health check: http://localhost:8000/health → OK
✅ Chat test: response received
✅ Swagger UI: http://localhost:8000/docs → Loads
```

### 6.2 Ports Overview
| Component | Port | Status |
|-----------|------|--------|
| Backend API | 8000 | ✅ Running |
| Qdrant DB | 6333 | ✅ Running |
| React Dev | 3000 | ⏸️ Optional |
| .NET Gateway | 5000 | ⏸️ Optional |

---

## ⚠️ PHẦN 7: TROUBLESHOOTING - KHẮC PHỤC SỰ CỐ

### 7.1 "Port 8000 already in use"
```powershell
# Find process using port 8000
netstat -ano | findstr 8000

# Kill process (replace PID)
taskkill /PID 12345 /F

# Hoặc dùng port khác:
python -m uvicorn src.api.main:app --port 8001
```

### 7.2 "Invalid API key"
```
❌ Error: Response 400 - Invalid API key
```

**Fix:**
- [ ] Go to https://ai.google.dev
- [ ] Create new API Key
- [ ] Update `.env` file
- [ ] Restart backend (`start.bat`)

### 7.3 "Connection refused" (Qdrant)
```
❌ Error: Connection refused to 127.0.0.1:6333
```

**Fix:**
- [ ] Kiểm tra file `start.bat` đã start Qdrant?
- [ ] Manual start Qdrant:
```cmd
docker run -d -p 6333:6333 qdrant/qdrant:latest
```
- [ ] Hoặc cài Docker Desktop từ: https://www.docker.com/products/docker-desktop

### 7.4 "ModuleNotFoundError" (Missing Python packages)
```
❌ Error: ModuleNotFoundError
```

**Fix:**
```cmd
cd backend
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 7.5 "Python not found"
```
❌ Error: 'python' is not recognized
```

**Fix:**
- [ ] Install Python 3.9+: https://www.python.org
- [ ] ⚠️ CHECK: "Add Python to PATH"
- [ ] Restart Command Prompt

### 7.6 ".env file not found"
```
❌ Error: .env not found
```

**Fix:**
```cmd
cd backend
copy .env.example .env
# Edit .env và điền GEMINI_API_KEY
```

### 7.7 "Timeout on API call"
```
❌ Error: Request timeout (>30s)
```

**Fix:**
- [ ] Check internet connection
- [ ] Gemini API có quá tải? Try đăng nhập trực tiếp: https://generativelanguage.googleapis.com
- [ ] Increase timeout trong code
- [ ] Check Qdrant is connecting

### 7.8 Test suite fails
```cmd
# Chạy test suite:
cd backend
python test_assistant.py

# Nếu fail, check logs
```

---

## 🚀 PHẦN 8: NEXT STEPS - BƯỚC TIẾP THEO

### 8.1 Immediate (Ngay lập tức)
- [ ] ✅ Backend running
- [ ] ✅ All health checks passed
- [ ] ⏭️ Read `INTEGRATION_GUIDE.md`
- [ ] ⏭️ Add custom documents to `sample_docs/`

### 8.2 This Week (Tuần này)
- [ ] Add your legacy ERP documentation
- [ ] Test with real scenarios
- [ ] Integrate React widget into your app
- [ ] Fine-tune knowledge base

### 8.3 Before Production (Trước production)
- [ ] Test .NET Gateway integration (if applicable)
- [ ] Load testing
- [ ] Security review
- [ ] API key rotation setup
- [ ] Logging & monitoring setup

---

## 📊 DASHBOARD - KIỂM TRA HỆ THỐNG

### Quick Status Check Script
Tạo file `check_status.ps1` (PowerShell):

```powershell
Write-Host "=== ERP Smart Assistant - Status Check ===" -ForegroundColor Green

# Check Python
try {
    $python = python --version 2>&1
    Write-Host "✓ Python: $python" -ForegroundColor Green
} catch {
    Write-Host "✗ Python: NOT INSTALLED" -ForegroundColor Red
}

# Check Backend
try {
    $health = Invoke-RestMethod -Uri "http://localhost:8000/health" -TimeoutSec 5
    Write-Host "✓ Backend: RUNNING" -ForegroundColor Green
} catch {
    Write-Host "✗ Backend: NOT RUNNING or UNREACHABLE" -ForegroundColor Red
}

# Check Qdrant
try {
    $qdrant = Invoke-RestMethod -Uri "http://localhost:6333/health" -TimeoutSec 5
    Write-Host "✓ Qdrant: RUNNING" -ForegroundColor Green
} catch {
    Write-Host "✗ Qdrant: NOT RUNNING" -ForegroundColor Red
}

# Check Ports
Write-Host "`n=== Port Status ===" -ForegroundColor Cyan
$ports = @(8000, 6333, 3000, 5000)
foreach ($port in $ports) {
    $connection = Test-NetConnection -ComputerName 127.0.0.1 -Port $port -WarningAction SilentlyContinue
    if ($connection.TcpTestSucceeded) {
        Write-Host "✓ Port $port: OPEN" -ForegroundColor Green
    } else {
        Write-Host "✗ Port $port: CLOSED" -ForegroundColor Yellow
    }
}
```

**Chạy:**
```powershell
.\check_status.ps1
```

---

## 📚 REFERENCE - TÀI LIỆU THAM KHẢO

| Document | Purpose | Time |
|----------|---------|------|
| `QUICK_START.md` | 5-minute overview | 5 min |
| `backend/README.md` | Complete technical reference | 30 min |
| `INTEGRATION_GUIDE.md` | How to integrate | 20 min |
| `DEPLOYMENT_GUIDE.md` | Production deployment | 15 min |
| `smart-erp-assistant-architect.md` | System design & architecture | 20 min |

---

## 🔗 USEFUL LINKS

| Link | Purpose |
|------|---------|
| http://localhost:8000/health | Health check |
| http://localhost:8000/docs | Swagger UI (API docs) |
| http://localhost:8000/api/info | System info |
| https://ai.google.dev | Gemini API Key |
| http://localhost:3000 | React Dev Server (if running) |

---

## 💡 TIPS & TRICKS

### Tip 1: Keep window layout organized
```
┌─────────────────┬──────────────────┐
│  Backend (Py)   │  PowerShell/CMD   │
│  (running)      │  (test commands)  │
├─────────────────┼──────────────────┤
│  Browser        │  VS Code/Editor   │
│  Swagger/Chat   │  (edit files)     │
└─────────────────┴──────────────────┘
```

### Tip 2: Quick restart backend
```cmd
# Ctrl+C in backend window, then:
start.bat
```

### Tip 3: Reset everything
```cmd
cd backend
# Remove old Qdrant data (if needed)
docker stop $(docker ps -q)
# Restart fresh:
start.bat
```

### Tip 4: Check logs
```cmd
# Backend logs
type nohup.out  # if created

# Or tail logs
Get-Content -Tail 20 -Wait nohup.out  # PowerShell
```

---

## ✅ FINAL CHECKLIST

Copy this checklist to Notepad and mark progress:

```
WINDOWS LOCAL DEPLOYMENT - FINAL CHECKLIST
═══════════════════════════════════════════════

PHASE 1: PREPARATION
[ ] API Key from Gemini AI
[ ] Project folder ready (d:\AI-First\ERP\smart-assistant)
[ ] Python 3.9+ installed
[ ] Internet connection OK

PHASE 2: BACKEND SETUP
[ ] cd backend
[ ] .env file created with GEMINI_API_KEY
[ ] Ran start.bat
[ ] Backend window showing "Uvicorn running..."

PHASE 3: VERIFICATION
[ ] curl http://localhost:8000/health → returns ok
[ ] curl http://localhost:8000/api/info → returns system info
[ ] curl -X POST /api/chat → returns response with sources
[ ] http://localhost:8000/docs → Swagger UI loads

PHASE 4: INTEGRATION (Optional)
[ ] React component accessible
[ ] .NET Gateway location verified
[ ] Test files reviewed

PHASE 5: FINAL
[ ] All health checks passed
[ ] Ready for custom data
[ ] Ready for production deployment

═══════════════════════════════════════════════
STATUS: ✅ READY TO USE
═══════════════════════════════════════════════
```

---

## 🎯 SUCCESS CRITERIA

You know it's working when:

✅ Backend started without errors  
✅ Health check returns `{ "status": "ok" }`  
✅ Chat API returns response with sources  
✅ No Python/Module errors  
✅ Ports 8000 & 6333 accessible  
✅ Swagger UI shows 7 endpoints  

---

## 📞 SUPPORT

**Quick help:**
1. Check `QUICK_START.md` (5 min)
2. Reference `backend/README.md` (30 min)
3. Run PowerShell script above (check_status.ps1)
4. Review troubleshooting section above

**Common issues:**
- Python not found → Install Python + add to PATH
- Port in use → Kill process or use different port
- API key invalid → Create new key at ai.google.dev
- Qdrant not running → Docker pull/run Qdrant image

---

**🎉 Bây giờ bạn đã sẵn sàng!**

**Next step: Read `INTEGRATION_GUIDE.md` để nhúng vào ERP của bạn**

---

*Last Updated: January 29, 2026*  
*Version: 1.0 - Windows Local Deployment*
