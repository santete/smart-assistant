"""
.NET Gateway API - Bridge between ERP and Python AI Engine
This acts as a wrapper for the FastAPI backend for .NET integration
"""

using Microsoft.AspNetCore.Builder;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.DependencyInjection;
using System;
using System.Collections.Generic;
using System.Net.Http;
using System.Text;
using System.Text.Json;
using System.Threading.Tasks;

namespace ERPAssistant.Api
{
    public class ChatRequest
    {
        public string Question { get; set; }
        public int TopK { get; set; } = 5;
        public float ScoreThreshold { get; set; } = 0.5f;
    }

    public class ChatResponse
    {
        public string Answer { get; set; }
        public List<Dictionary<string, object>> Sources { get; set; }
        public string Question { get; set; }
    }

    public class ERPAssistantClient
    {
        private readonly HttpClient _httpClient;
        private readonly string _baseUrl;

        public ERPAssistantClient(HttpClient httpClient, IConfiguration configuration)
        {
            _httpClient = httpClient;
            _baseUrl = configuration.GetValue<string>("ERPAssistant:BaseUrl") ?? "http://localhost:8000";
        }

        public async Task<ChatResponse> ChatAsync(string question, int topK = 5, float scoreThreshold = 0.5f)
        {
            try
            {
                var request = new ChatRequest
                {
                    Question = question,
                    TopK = topK,
                    ScoreThreshold = scoreThreshold
                };

                var json = JsonSerializer.Serialize(request);
                var content = new StringContent(json, Encoding.UTF8, "application/json");

                var response = await _httpClient.PostAsync($"{_baseUrl}/api/chat", content);
                response.EnsureSuccessStatusCode();

                var responseContent = await response.Content.ReadAsStringAsync();
                var chatResponse = JsonSerializer.Deserialize<ChatResponse>(responseContent);

                return chatResponse;
            }
            catch (Exception ex)
            {
                throw new Exception($"Error calling ERP Assistant API: {ex.Message}", ex);
            }
        }

        public async Task<bool> HealthCheckAsync()
        {
            try
            {
                var response = await _httpClient.GetAsync($"{_baseUrl}/health");
                return response.IsSuccessStatusCode;
            }
            catch
            {
                return false;
            }
        }
    }

    public static class ServiceExtensions
    {
        public static IServiceCollection AddERPAssistant(this IServiceCollection services, IConfiguration configuration)
        {
            services.AddHttpClient<ERPAssistantClient>();
            return services;
        }
    }

    // Sample Controller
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
            try
            {
                var response = await _client.ChatAsync(request.Question, request.TopK, request.ScoreThreshold);
                return Ok(response);
            }
            catch (Exception ex)
            {
                return StatusCode(500, new { error = ex.Message });
            }
        }

        [HttpGet("health")]
        public async Task<IActionResult> Health()
        {
            var isHealthy = await _client.HealthCheckAsync();
            return isHealthy ? Ok(new { status = "ok" }) : StatusCode(503, new { status = "unavailable" });
        }
    }
}
