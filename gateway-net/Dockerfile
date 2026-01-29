FROM mcr.microsoft.com/dotnet/sdk:8.0 AS build
WORKDIR /src

# Copy project file
COPY ["ERPAssistantGateway/ERPAssistantGateway.csproj", "ERPAssistantGateway/"]

# Restore dependencies
RUN dotnet restore "ERPAssistantGateway/ERPAssistantGateway.csproj"

# Copy source code
COPY . .

# Build
RUN dotnet build "ERPAssistantGateway/ERPAssistantGateway.csproj" -c Release -o /app/build

# Publish
FROM build AS publish
RUN dotnet publish "ERPAssistantGateway/ERPAssistantGateway.csproj" -c Release -o /app/publish

# Runtime stage
FROM mcr.microsoft.com/dotnet/aspnet:8.0
WORKDIR /app

COPY --from=publish /app/publish .

EXPOSE 8080
EXPOSE 8443

ENTRYPOINT ["dotnet", "ERPAssistantGateway.dll"]
