# 🔗 .NET Gateway Integration Guide

Complete guide to integrate ERP Assistant Gateway into your ERP system.

## Architecture Overview

```
Your ERP System (.NET)
        ↓ (HTTP REST)
ERP Assistant Gateway (.NET)
        ↓ (HTTP REST)
Python AI Engine (FastAPI)
        ↓
Gemini AI + Vector DB
```

---

## Integration Option 1: Standalone Gateway

**Use this if:** You want a separate service that your ERP calls

### Setup

1. **Clone/Copy the gateway project**
   ```bash
   cd gateway-net
   dotnet restore
   dotnet run
   ```

2. **Configure your ERP to call the gateway**
   ```csharp
   // In your ERP
   var assistantUrl = "http://gateway-server:5000";
   var response = await _httpClient.PostAsJsonAsync(
       $"{assistantUrl}/api/assistant/chat",
       new { question = userQuestion }
   );
   ```

3. **Update gateway config**
   ```json
   {
     "ERPAssistant": {
       "BaseUrl": "http://python-api:8000"
     }
   }
   ```

---

## Integration Option 2: Embedded in Existing ERP Project

**Use this if:** You want to add it directly to your existing .NET ERP

### Step 1: Copy Files

Copy these folders to your project:
```
YourERPProject/
├── Services/
│   └── ERPAssistantClient.cs      (copy from gateway/Services/)
├── Models/
│   └── ChatModels.cs               (copy from gateway/Models/)
└── Controllers/
    └── AssistantController.cs       (copy from gateway/Controllers/)
```

### Step 2: Register Service

In `Program.cs`:
```csharp
// Add this line
builder.Services.AddERPAssistant(builder.Configuration);

// Add CORS if needed
builder.Services.AddCors(options =>
{
    options.AddPolicy("AllowAll", policy =>
    {
        policy.AllowAnyOrigin().AllowAnyMethod().AllowAnyHeader();
    });
});

// After var app = builder.Build();
app.UseCors("AllowAll");
```

### Step 3: Update Configuration

In `appsettings.json`:
```json
{
  "ERPAssistant": {
    "BaseUrl": "http://localhost:8000",
    "TimeoutSeconds": 30
  }
}
```

### Step 4: Use in Your Controllers

```csharp
[ApiController]
[Route("api/erp")]
public class YourERPController : ControllerBase
{
    private readonly IERPAssistantClient _assistantClient;
    private readonly ILogger<YourERPController> _logger;

    public YourERPController(
        IERPAssistantClient assistantClient,
        ILogger<YourERPController> logger)
    {
        _assistantClient = assistantClient;
        _logger = logger;
    }

    [HttpPost("search-feature")]
    public async Task<IActionResult> SearchFeature([FromBody] string question)
    {
        try
        {
            var request = new ChatRequest { Question = question };
            var response = await _assistantClient.ChatAsync(request);
            
            return Ok(new
            {
                success = true,
                data = response
            });
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Error searching feature");
            return StatusCode(500, new { error = ex.Message });
        }
    }

    [HttpGet("assistant-status")]
    public async Task<IActionResult> GetStatus()
    {
        var health = await _assistantClient.HealthCheckAsync();
        return Ok(health);
    }
}
```

---

## Integration Option 3: In a Middleware/Service

**Use this if:** You want transparent integration across all requests

### Custom Service

```csharp
public interface IFeatureHelpService
{
    Task<string> GetHelpAsync(string featureName);
    Task<ChatResponse> AskAssistantAsync(string question);
}

public class FeatureHelpService : IFeatureHelpService
{
    private readonly IERPAssistantClient _assistantClient;
    private readonly ILogger<FeatureHelpService> _logger;

    public FeatureHelpService(
        IERPAssistantClient assistantClient,
        ILogger<FeatureHelpService> logger)
    {
        _assistantClient = assistantClient;
        _logger = logger;
    }

    public async Task<string> GetHelpAsync(string featureName)
    {
        try
        {
            var query = $"Hướng dẫn sử dụng tính năng: {featureName}";
            var response = await _assistantClient.ChatAsync(
                new ChatRequest { Question = query }
            );
            return response?.Answer ?? "Không tìm thấy thông tin";
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Error getting help for feature: {Feature}", featureName);
            return "Tạm thời không thể lấy hỗ trợ";
        }
    }

    public async Task<ChatResponse> AskAssistantAsync(string question)
    {
        return await _assistantClient.ChatAsync(new ChatRequest { Question = question });
    }
}
```

Register in `Program.cs`:
```csharp
builder.Services.AddScoped<IFeatureHelpService, FeatureHelpService>();
```

Use anywhere:
```csharp
public class UsersController : ControllerBase
{
    private readonly IFeatureHelpService _helpService;

    public UsersController(IFeatureHelpService helpService)
    {
        _helpService = helpService;
    }

    [HttpGet("{id}/help")]
    public async Task<IActionResult> GetUserManagementHelp()
    {
        var help = await _helpService.GetHelpAsync("User Management");
        return Ok(help);
    }
}
```

---

## Integration Option 4: UI Context Help

**Use this if:** You want help buttons in UI that call the assistant

### ASP.NET Razor Page

```html
@page "/users"
@{
    ViewData["Title"] = "User Management";
}

<div class="page-header">
    <h1>@ViewData["Title"]</h1>
    <button class="btn btn-info" onclick="showHelp()">? Help</button>
</div>

<script>
async function showHelp() {
    const response = await fetch('/api/assistant/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            question: 'Làm sao để quản lý người dùng?',
            topK: 3
        })
    });
    
    const data = await response.json();
    alert(data.answer);
}
</script>
```

### Blazor Component

```razor
@page "/users"
@inject HttpClient Http

<div class="page-header">
    <h1>User Management</h1>
    <button class="btn btn-info" @onclick="ShowHelp">? Help</button>
</div>

@code {
    private async Task ShowHelp()
    {
        var request = new ChatRequest 
        { 
            Question = "Làm sao để quản lý người dùng?",
            TopK = 3
        };
        
        var response = await Http.PostAsJsonAsync("/api/assistant/chat", request);
        var result = await response.Content.ReadAsAsync<ChatResponse>();
        
        // Show result in UI
    }
}
```

---

## Full Example: Feature-Specific Help

```csharp
[ApiController]
[Route("api/erp/features")]
public class FeatureHelpController : ControllerBase
{
    private readonly IERPAssistantClient _assistantClient;
    private readonly ILogger<FeatureHelpController> _logger;

    // Dictionary mapping features to help questions
    private static readonly Dictionary<string, string> FeatureQuestions = new()
    {
        ["invoice-export"] = "Làm sao để xuất hóa đơn?",
        ["stock-report"] = "Làm sao để xem báo cáo tồn kho?",
        ["payment-voucher"] = "Làm sao để tạo phiếu chi?",
        ["goods-receipt"] = "Làm sao để nhập kho?",
        ["sales-summary"] = "Làm sao để xem báo cáo doanh số?",
    };

    public FeatureHelpController(
        IERPAssistantClient assistantClient,
        ILogger<FeatureHelpController> logger)
    {
        _assistantClient = assistantClient;
        _logger = logger;
    }

    [HttpGet("{featureId}/help")]
    public async Task<IActionResult> GetFeatureHelp(string featureId)
    {
        try
        {
            if (!FeatureQuestions.TryGetValue(featureId, out var question))
            {
                return NotFound(new { error = "Feature not found" });
            }

            var response = await _assistantClient.ChatAsync(
                new ChatRequest { Question = question, TopK = 5 }
            );

            return Ok(new
            {
                featureId,
                help = response
            });
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Error getting help for feature: {Feature}", featureId);
            return StatusCode(500, new { error = ex.Message });
        }
    }

    [HttpPost("search")]
    public async Task<IActionResult> SearchFeature([FromBody] SearchRequest request)
    {
        try
        {
            var response = await _assistantClient.ChatAsync(
                new ChatRequest 
                { 
                    Question = request.Query,
                    TopK = request.TopK ?? 5
                }
            );

            return Ok(response);
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Error searching features");
            return StatusCode(500, new { error = ex.Message });
        }
    }
}

public class SearchRequest
{
    public string Query { get; set; } = string.Empty;
    public int? TopK { get; set; }
}
```

---

## Testing

### Unit Test Example

```csharp
[TestClass]
public class AssistantControllerTests
{
    private Mock<IERPAssistantClient> _mockClient = null!;
    private AssistantController _controller = null!;

    [TestInitialize]
    public void Setup()
    {
        _mockClient = new Mock<IERPAssistantClient>();
        var mockLogger = new Mock<ILogger<AssistantController>>();
        _controller = new AssistantController(_mockClient.Object, mockLogger.Object);
    }

    [TestMethod]
    public async Task Chat_WithValidQuestion_ReturnsResponse()
    {
        // Arrange
        var request = new ChatRequest { Question = "Test?" };
        var expectedResponse = new ChatResponse 
        { 
            Answer = "Test answer",
            Question = "Test?"
        };
        
        _mockClient
            .Setup(c => c.ChatAsync(It.IsAny<ChatRequest>(), It.IsAny<CancellationToken>()))
            .ReturnsAsync(expectedResponse);

        // Act
        var result = await _controller.Chat(request);

        // Assert
        var okResult = Assert.IsInstanceOfType(result, typeof(OkObjectResult));
        var returnValue = ((OkObjectResult)okResult).Value as ChatResponse;
        Assert.IsNotNull(returnValue);
        Assert.AreEqual("Test answer", returnValue.Answer);
    }
}
```

---

## Deployment

### IIS Deployment

1. **Publish Project**
   ```bash
   dotnet publish -c Release -o ./publish
   ```

2. **Create IIS Application**
   - Create App Pool (.NET 8, Integrated)
   - Create Application pointing to publish folder
   - Start application

3. **Configure appsettings.json**
   ```json
   {
     "ERPAssistant": {
       "BaseUrl": "http://api-server.internal:8000"
     }
   }
   ```

### Docker Deployment

```bash
# Build
docker build -t erp-gateway:latest .

# Run with environment variable
docker run -e ERPAssistant__BaseUrl=http://api:8000 \
           -p 5000:8080 \
           erp-gateway:latest
```

### Azure App Service

```bash
# Create deployment package
dotnet publish -c Release --self-contained false -o ./publish
Compress-Archive -Path ./publish/* -DestinationPath publish.zip

# Deploy
az webapp deployment source config-zip \
  --resource-group myResourceGroup \
  --name myGateway \
  --src publish.zip
```

---

## Monitoring & Logging

### Add Application Insights

```csharp
builder.Services.AddApplicationInsightsTelemetry();
```

### Custom Logging

```csharp
builder.Logging.AddFile("logs/gateway-{Date}.txt");
```

### Health Check Endpoint

```bash
curl http://localhost:5000/api/assistant/health
```

---

## Security Best Practices

### 1. Store Configuration Securely

**Azure Key Vault:**
```csharp
var keyVaultUrl = new Uri("https://myvault.vault.azure.net/");
var credential = new DefaultAzureCredential();
builder.Configuration.AddAzureKeyVault(keyVaultUrl, credential);
```

### 2. Add Authentication

```csharp
builder.Services.AddAuthentication().AddJwtBearer(options =>
{
    options.Authority = "https://your-auth-server";
    options.Audience = "your-api";
});

// In controller
[Authorize]
[HttpPost("chat")]
public async Task<IActionResult> Chat([FromBody] ChatRequest request)
{
    // Protected endpoint
}
```

### 3. Enable HTTPS

```csharp
app.UseHttpsRedirection();
```

---

## Troubleshooting

### Connection Issues
```csharp
// Add detailed logging
builder.Logging.SetMinimumLevel(LogLevel.Debug);

// The logs will show connection issues
```

### Timeout Issues
```json
{
  "ERPAssistant": {
    "TimeoutSeconds": 60  // Increase timeout
  }
}
```

### CORS Issues
```csharp
app.UseCors(policy =>
{
    policy.WithOrigins("http://localhost:3000")
          .AllowAnyMethod()
          .AllowAnyHeader()
          .AllowCredentials();
});
```

---

## Next Steps

1. ✅ Choose integration option
2. ⏭️ Implement in your ERP
3. ⏭️ Test thoroughly
4. ⏭️ Deploy to production
5. ⏭️ Monitor & optimize

---

**Integration complete! 🎉**
