namespace ERPAssistantGateway.Models
{
    public class ChatRequest
    {
        public string Question { get; set; } = string.Empty;
        public int TopK { get; set; } = 5;
        public float ScoreThreshold { get; set; } = 0.5f;
    }

    public class ChatSource
    {
        public int Id { get; set; }
        public float Score { get; set; }
        public Dictionary<string, object>? Payload { get; set; }
    }

    public class ChatResponse
    {
        public string Answer { get; set; } = string.Empty;
        public List<ChatSource> Sources { get; set; } = new();
        public string Question { get; set; } = string.Empty;
    }

    public class SystemInfoResponse
    {
        public string SystemName { get; set; } = string.Empty;
        public string Version { get; set; } = string.Empty;
        public string EmbeddingModel { get; set; } = string.Empty;
        public string LlmModel { get; set; } = string.Empty;
        public string VectorDb { get; set; } = string.Empty;
        public bool Initialized { get; set; }
    }

    public class HealthResponse
    {
        public string Status { get; set; } = "ok";
        public bool Initialized { get; set; }
        public string ApiVersion { get; set; } = "1.0.0";
    }
}
