Write-Host "Auditing Azure OpenAI PTU/TPM utilization across AI Services Landing Zone..."
az cognitiveservices account list --query "[].{Name:name, Kind:kind, Sku:sku.name}" -o table