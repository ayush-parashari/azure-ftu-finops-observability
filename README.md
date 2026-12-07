# Azure FTU (Fair Tenant Usage) FinOps & Observability

![FinOps](https://img.shields.io/badge/FinOps-FTU_Chargeback-10B981?style=for-the-badge)
![Observability](https://img.shields.io/badge/Observability-Event_Hubs_%7C_Monitor-0078D4?style=for-the-badge&logo=microsoftazure)

Production-ready automation for **Fair Tenant Usage (FTU)** token/usage tracking, **Cosmos DB** chargeback storage, **Power BI** reporting, and **Azure Policy** governance across the **AI Hub Landing Zone**.

## Telemetry & FTU Flow

```mermaid
flowchart LR
    APIM["API Management (OpenAI Endpoints)"] --> EH["Event Hubs"]
    EH --> Func["Function App (FTU Processor)"]
    Func --> Cosmos["Azure Cosmos DB (Usage Store)"]
    Cosmos --> PBI["Power BI (Chargeback Dashboards)"]
```

## Repository Structure

```text
azure-ftu-finops-observability/
├── automation/
│   ├── ftu-usage-processor.py
│   └── rightsize-ai-endpoints.ps1
├── policies/
│   └── azure-policy-ai-governance.json
├── dashboards/
│   └── ftu-powerbi-schema.json
├── .gitignore
└── LICENSE
```