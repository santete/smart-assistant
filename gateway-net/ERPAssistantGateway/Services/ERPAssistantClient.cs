using ERPAssistantGateway.Models;
using System.Net.Http.Json;

namespace ERPAssistantGateway.Services
{
    public interface IERPAssistantClient
    {
        Task<ChatResponse?> ChatAsync(ChatRequest request, CancellationToken cancellationToken = default);
        Task<HealthResponse?> HealthCheckAsync(CancellationToken cancellationToken = default);
        Task<SystemInfoResponse?> GetSystemInfoAsync(CancellationToken cancellationToken = default);
    }

    public class ERPAssistantClient : IERPAssistantClient
    {
        private readonly HttpClient _httpClient;
        private readonly string _baseUrl;
        private readonly ILogger<ERPAssistantClient> _logger;

        public ERPAssistantClient(
            HttpClient httpClient,
            IConfiguration configuration,
            ILogger<ERPAssistantClient> logger)
        {
            _httpClient = httpClient;
            _baseUrl = configuration.GetValue<string>("ERPAssistant:BaseUrl") 
                ?? throw new InvalidOperationException("ERPAssistant:BaseUrl not configured");
            _logger = logger;
        }

        public async Task<ChatResponse?> ChatAsync(ChatRequest request, CancellationToken cancellationToken = default)
        {
            try
            {
                _logger.LogInformation("Sending chat request: {Question}", request.Question);

                var response = await _httpClient.PostAsJsonAsync(
                    $"{_baseUrl}/api/chat",
                    request,
                    cancellationToken: cancellationToken);

                response.EnsureSuccessStatusCode();

                var result = await response.Content.ReadAsAsync<ChatResponse>(cancellationToken);
                
                _logger.LogInformation("Chat response received with {SourceCount} sources", 
                    result?.Sources.Count ?? 0);

                return result;
            }
            catch (HttpRequestException ex)
            {
                _logger.LogError(ex, "HTTP error calling ERP Assistant API");
                throw new InvalidOperationException($"Error calling ERP Assistant API: {ex.Message}", ex);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Unexpected error calling ERP Assistant API");
                throw;
            }
        }

        public async Task<HealthResponse?> HealthCheckAsync(CancellationToken cancellationToken = default)
        {
            try
            {
                var response = await _httpClient.GetAsync(
                    $"{_baseUrl}/health",
                    cancellationToken: cancellationToken);

                if (!response.IsSuccessStatusCode)
                {
                    _logger.LogWarning("Health check returned status: {StatusCode}", response.StatusCode);
                    return null;
                }

                return await response.Content.ReadAsAsync<HealthResponse>(cancellationToken);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error checking health status");
                return null;
            }
        }

        public async Task<SystemInfoResponse?> GetSystemInfoAsync(CancellationToken cancellationToken = default)
        {
            try
            {
                var response = await _httpClient.GetAsync(
                    $"{_baseUrl}/api/info",
                    cancellationToken: cancellationToken);

                response.EnsureSuccessStatusCode();

                return await response.Content.ReadAsAsync<SystemInfoResponse>(cancellationToken);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error getting system info");
                return null;
            }
        }
    }

    // Extension method for HttpContent
    public static class HttpContentExtensions
    {
        public static async Task<T?> ReadAsAsync<T>(this HttpContent content, CancellationToken cancellationToken = default)
        {
            try
            {
                return await content.ReadAsAsync<T>(cancellationToken);
            }
            catch
            {
                // If deserialization fails, return null
                return default;
            }
        }
    }

    public static class ServiceCollectionExtensions
    {
        public static IServiceCollection AddERPAssistant(
            this IServiceCollection services,
            IConfiguration configuration)
        {
            var baseUrl = configuration.GetValue<string>("ERPAssistant:BaseUrl")
                ?? throw new InvalidOperationException("ERPAssistant:BaseUrl not configured in appsettings.json");

            var timeout = configuration.GetValue<int>("ERPAssistant:TimeoutSeconds", 30);

            services
                .AddHttpClient<IERPAssistantClient, ERPAssistantClient>()
                .ConfigureHttpClient(client =>
                {
                    client.BaseAddress = new Uri(baseUrl);
                    client.Timeout = TimeSpan.FromSeconds(timeout);
                    client.DefaultRequestHeaders.Add("Accept", "application/json");
                })
                .SetHandlerLifetime(TimeSpan.FromMinutes(5));

            return services;
        }
    }
}
