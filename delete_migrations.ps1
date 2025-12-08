# delete_migrations.ps1

Write-Host "Starting migration cleanup..." -ForegroundColor Yellow

# Find and delete all migration files except __init__.py
Get-ChildItem -Path . -Recurse -Filter "migrations" -Directory | ForEach-Object {
    $migrationDir = $_.FullName
    Write-Host "Processing: $migrationDir"
    
    Get-ChildItem -Path $migrationDir -File | Where-Object {
        $_.Name -ne "__init__.py" -and $_.Name -ne "__pycache__"
    } | ForEach-Object {
        Write-Host "Deleting: $($_.Name)" -ForegroundColor Red
        Remove-Item $_.FullName -Force
    }
}

Write-Host "Migration files deleted successfully!" -ForegroundColor Green
Write-Host "Don't forget to run: python manage.py makemigrations" -ForegroundColor Cyan