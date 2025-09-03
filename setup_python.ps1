# Définir l'URL de téléchargement
$pythonInstallerUrl = "https://www.python.org/ftp/python/3.10.11/python-3.10.11-amd64.exe"
$pythonInstallerPath = "$env:TEMP\python-3.10.11-amd64.exe"

Write-Output "Téléchargement de Python 3.10.11..."
Invoke-WebRequest -Uri $pythonInstallerUrl -OutFile $pythonInstallerPath

Write-Output "Installation silencieuse de Python avec ajout au PATH..."
Start-Process -Wait -FilePath $pythonInstallerPath -ArgumentList "/quiet InstallAllUsers=1 PrependPath=1 Include_test=0"

# Vérification de l'installation
$pythonPath = "C:\Program Files\Python310\python.exe"
$pipPath = "C:\Program Files\Python310\Scripts\pip.exe"

if ((Test-Path $pythonPath) -and (Test-Path $pipPath)) {
    Write-Output "Python installé avec succès."

    # Définir les alias pour la session PowerShell actuelle
    Set-Alias python $pythonPath
    Set-Alias pip $pipPath

    Write-Output "Alias 'python' et 'pip' définis pour cette session."
    python --version
    pip --version
} else {
    Write-Error "L'installation a échoué. Python non trouvé à l'emplacement attendu."
}
