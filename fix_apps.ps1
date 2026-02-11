$apps = "users", "market_data", "analysis", "trading", "backtesting", "notifications", "api", "webhooks", "dashboard"
foreach ($app in $apps) {
    $path = "apps/$app/apps.py"
    if (Test-Path $path) {
        $content = Get-Content $path
        $newContent = $content -replace "name = '$app'", "name = 'apps.$app'"
        Set-Content -Path $path -Value $newContent
        Write-Host "Fixed apps.$app"
    }
    else {
        Write-Host "Missing $app/apps.py"
    }
}
