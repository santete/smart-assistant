# 🚀 .NET Gateway Setup Guide

## Quick Start

### Windows (Visual Studio)
1. Open `ERPAssistantGateway.csproj` in Visual Studio 2022+
2. Press `F5` to run
3. Swagger opens automatically

### Windows (Command Line)
```bash
cd ERPAssistantGateway
dotnet restore
dotnet run
```

### Linux/Mac
```bash
dotnet restore
dotnet run
# Access at http://localhost:5000
```

### Docker
```bash
docker build -t erp-gateway:latest .
docker run -p 5000:8080 erp-gateway:latest
```

## Configuration

Before running, ensure Python API is accessible:

**appsettings.json:**
```json
{
  "ERPAssistant": {
    "BaseUrl": "http://localhost:8000",  // Change if needed
    "TimeoutSeconds": 30
  }
}
```

## Check if Running

```bash
curl http://localhost:5000/api/assistant/health
```

Expected response:
```json
{
  "status": "ok",
  "initialized": true,
  "apiVersion": "1.0.0"
}
```

## What This Project Does

- ✅ Wraps Python REST API
- ✅ Provides .NET-friendly interface
- ✅ Handles HTTP communication
- ✅ Offers Swagger documentation
- ✅ Ready to integrate into ERP

## Integration Example

```csharp
// In your ERP controller
[ApiController]
[Route("api/erp")]
public class ERPController : ControllerBase
{
    private readonly IERPAssistantClient _assistant;

    public ERPController(IERPAssistantClient assistant)
    {
        _assistant = assistant;
    }

    [HttpPost("ask-assistant")]
    public async Task<IActionResult> AskAssistant(string question)
    {
        var response = await _assistant.ChatAsync(
            new ChatRequest { Question = question }
        );
        return Ok(response);
    }
}
```

## Key Files

| File | Purpose |
|------|---------|
| `Program.cs` | Application startup |
| `Controllers/AssistantController.cs` | API endpoints |
| `Services/ERPAssistantClient.cs` | HTTP client |
| `Models/Models.cs` | Request/Response types |
| `appsettings.json` | Configuration |

## Troubleshooting

### Won't Start
```bash
# Check .NET SDK version (need 8.0+)
dotnet --version

# Try restore then run
dotnet restore
dotnet run
```

### Can't Connect to Python API
- Verify Python API is running: `curl http://localhost:8000/health`
- Update `BaseUrl` in appsettings.json
- Check firewall/network

### Port Already in Use
```bash
# Use different port
dotnet run --urls "http://localhost:5001"
```

## Next Steps

1. ✅ Verify it runs
2. ⏭️ Test endpoint: http://localhost:5000/swagger
3. ⏭️ Integrate into your ERP
4. ⏭️ Deploy to production

---

**Done! Your .NET Gateway is ready! 🎉**
