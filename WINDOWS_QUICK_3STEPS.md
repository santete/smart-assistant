# ⚡ QUICK SUMMARY - Windows Setup (1 Page)

## In 3 Simple Steps in 5 minutes:

### STEP 1: Get API Key (2 min)
```
1. Go to: https://ai.google.dev
2. Click "Get API Key"
3. Copy the key (you'll need it in step 2)
```

### STEP 2: Setup & Start Backend (2 min)
```powershell
# 1. Open Command Prompt, go to:
cd d:\AI-First\ERP\smart-assistant\backend

# 2. Create .env file:
copy .env.example .env

# 3. Open .env with Notepad and paste your API key:
# GEMINI_API_KEY=AIzaSyD...

# 4. Run:
start.bat

# Expected: "Uvicorn running on: http://127.0.0.1:8000"
```
**👉 Leave this window open! Don't close it.**

### STEP 3: Test It Works (1 min)
```powershell
# Open NEW Command Prompt and run:
curl http://localhost:8000/health

# Expected response:
# {"status":"ok","message":"ERP Smart Assistant is running"}
```

---

## ✅ VERIFICATION CHECKLIST

```
☐ Python installed (python --version)
☐ API Key from Gemini (ai.google.dev)
☐ .env file created in backend/ folder
☐ start.bat executed (backend window running)
☐ Health check returns "ok"
☐ http://localhost:8000/docs loads (Swagger UI)
```

---

## 🔗 NEXT STEPS

| What | How | Time |
|------|-----|------|
| **View API Docs** | Open http://localhost:8000/docs | 2 min |
| **Full Setup Guide** | Read WINDOWS_LOCAL_DEPLOYMENT.md | 15 min |
| **Integrate .NET** | See gateway-net/README.md | 20 min |
| **Integrate React** | Copy frontend/ChatWidget.tsx | 10 min |
| **Add Your Data** | Add MD files to backend/src/data/sample_docs/ | 30 min |

---

## 🆘 QUICK TROUBLESHOOTING

| Problem | Fix |
|---------|-----|
| "Python not found" | Install Python 3.9+ from python.org |
| "Port 8000 in use" | Close other app or use port 8001 |
| "API key invalid" | Create new key at ai.google.dev |
| "No connection could be made... (WinError 10061)" | **See below** ⬇️ |
| "Qdrant is not running" | **See below** ⬇️ |
| "Module not found" | Run: `pip install -r requirements.txt` |

### 🔧 Fixing Qdrant Connection Issues

**Root cause:** Qdrant vector database isn't running.

**Solution A (Recommended - if you have Docker Desktop):**
```powershell
# Open new Command Prompt in backend folder:
cd d:\AI-First\ERP\smart-assistant\backend

# Run Qdrant startup script:
start_qdrant.bat

# Wait for "Qdrant is ready" message, then in another terminal:
start.bat
```

**Solution B (Install Docker Desktop):**
1. Download: https://www.docker.com/products/docker-desktop
2. Install and restart your computer
3. Run `start.bat` again

**Solution C (If you can't use Docker):**
1. Edit `backend/src/api/main.py` - comment out `_load_sample_data()` call
2. Modify `startup_event()` to skip Qdrant initialization
3. (Contact support for non-Docker alternatives)

---

## 📞 HELP

1. **Quick ref:** See WINDOWS_LOCAL_DEPLOYMENT.md
2. **Full docs:** See backend/README.md  
3. **Integration:** See INTEGRATION_GUIDE.md
4. **Run check:** Execute `check_windows_setup.bat`

---

## 🎯 YOU'RE DONE WHEN:

✅ Backend running locally  
✅ Health check passing  
✅ Swagger UI loads  
✅ Ready to add custom data or integrate into ERP  

**Ready? Let's go! 🚀**
