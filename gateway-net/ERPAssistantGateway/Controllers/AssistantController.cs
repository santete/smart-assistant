using ERPAssistantGateway.Models;
using ERPAssistantGateway.Services;
using Microsoft.AspNetCore.Mvc;

namespace ERPAssistantGateway.Controllers
{
    [ApiController]
    [Route("api/[controller]")]
    [Produces("application/json")]
    public class AssistantController : ControllerBase
    {
        private readonly IERPAssistantClient _assistantClient;
        private readonly ILogger<AssistantController> _logger;

        public AssistantController(
            IERPAssistantClient assistantClient,
            ILogger<AssistantController> logger)
        {
            _assistantClient = assistantClient;
            _logger = logger;
        }

        /// <summary>
        /// Chat with the ERP Smart Assistant
        /// </summary>
        /// <param name="request">Chat request with question</param>
        /// <param name="cancellationToken">Cancellation token</param>
        /// <returns>Chat response with answer and sources</returns>
        [HttpPost("chat")]
        [ProduceResponseType(StatusCodes.Status200OK)]
        [ProduceResponseType(StatusCodes.Status400BadRequest)]
        [ProduceResponseType(StatusCodes.Status500InternalServerError)]
        [ProduceResponseType(StatusCodes.Status503ServiceUnavailable)]
        public async Task<ActionResult<ChatResponse>> Chat(
            [FromBody] ChatRequest request,
            CancellationToken cancellationToken = default)
        {
            if (!ModelState.IsValid)
            {
                return BadRequest(ModelState);
            }

            if (string.IsNullOrWhiteSpace(request.Question))
            {
                return BadRequest(new { error = "Question cannot be empty" });
            }

            try
            {
                _logger.LogInformation("Processing chat request from user");

                var response = await _assistantClient.ChatAsync(request, cancellationToken);

                if (response == null)
                {
                    _logger.LogError("Assistant service returned null response");
                    return StatusCode(
                        StatusCodes.Status503ServiceUnavailable,
                        new { error = "Assistant service is currently unavailable" });
                }

                return Ok(response);
            }
            catch (InvalidOperationException ex)
            {
                _logger.LogError(ex, "Assistant service error");
                return StatusCode(
                    StatusCodes.Status503ServiceUnavailable,
                    new { error = ex.Message });
            }
            catch (OperationCanceledException)
            {
                _logger.LogWarning("Chat request was cancelled");
                return StatusCode(
                    StatusCodes.Status408RequestTimeout,
                    new { error = "Request timeout" });
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Unexpected error processing chat request");
                return StatusCode(
                    StatusCodes.Status500InternalServerError,
                    new { error = "An unexpected error occurred" });
            }
        }

        /// <summary>
        /// Health check endpoint
        /// </summary>
        /// <param name="cancellationToken">Cancellation token</param>
        /// <returns>Health status</returns>
        [HttpGet("health")]
        [ProduceResponseType(StatusCodes.Status200OK)]
        [ProduceResponseType(StatusCodes.Status503ServiceUnavailable)]
        public async Task<ActionResult<HealthResponse>> Health(CancellationToken cancellationToken = default)
        {
            try
            {
                var health = await _assistantClient.HealthCheckAsync(cancellationToken);

                if (health == null)
                {
                    return StatusCode(
                        StatusCodes.Status503ServiceUnavailable,
                        new { status = "unavailable" });
                }

                return Ok(health);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error checking health");
                return StatusCode(
                    StatusCodes.Status503ServiceUnavailable,
                    new { error = ex.Message });
            }
        }

        /// <summary>
        /// Get system information
        /// </summary>
        /// <param name="cancellationToken">Cancellation token</param>
        /// <returns>System information</returns>
        [HttpGet("info")]
        [ProduceResponseType(StatusCodes.Status200OK)]
        [ProduceResponseType(StatusCodes.Status503ServiceUnavailable)]
        public async Task<ActionResult<SystemInfoResponse>> Info(CancellationToken cancellationToken = default)
        {
            try
            {
                var info = await _assistantClient.GetSystemInfoAsync(cancellationToken);

                if (info == null)
                {
                    return StatusCode(
                        StatusCodes.Status503ServiceUnavailable,
                        new { error = "Unable to retrieve system information" });
                }

                return Ok(info);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error retrieving system info");
                return StatusCode(
                    StatusCodes.Status503ServiceUnavailable,
                    new { error = ex.Message });
            }
        }
    }
}
