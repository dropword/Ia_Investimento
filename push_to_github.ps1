# Push local project to GitHub remote
# Usage: Open PowerShell in this folder and run .\push_to_github.ps1

$ErrorActionPreference = 'Stop'

$remoteUrl = 'https://github.com/dropword/Ia_Investimento.git'
$branchName = 'main'

function Fail($message) {
    Write-Error $message
    exit 1
}

$gitExe = Get-Command git -ErrorAction SilentlyContinue
if (-not $gitExe) {
    $possibleGitPaths = @(
        'C:\Program Files\Git\cmd',
        'C:\Program Files\Git\bin',
        'C:\Program Files (x86)\Git\cmd',
        'C:\Program Files (x86)\Git\bin'
    )
    foreach ($path in $possibleGitPaths) {
        $gitPath = Join-Path $path 'git.exe'
        if (Test-Path $gitPath) {
            $env:PATH = "$path;$env:PATH"
            $gitExe = Get-Command git -ErrorAction SilentlyContinue
            break
        }
    }
}

if (-not $gitExe) {
    Fail 'Git não foi encontrado. Instale Git em https://git-scm.com/download/win e tente novamente.'
}

Write-Host "Usando git em $($gitExe.Source)"
Write-Host 'Iniciando push para GitHub...'

if (-not (Test-Path .git)) {
    git init
    Write-Host 'Repositório Git inicializado localmente.'
} else {
    Write-Host 'Repositório Git já existe localmente.'
}

git add -A

try {
    git commit -m 'Initial scaffold: modules, tests, CI, README' -q
    Write-Host 'Commit criado com sucesso.'
} catch {
    Write-Host 'Nenhuma mudança nova para commitar ou commit já existe.'
}

git branch -M $branchName

$existingRemote = $null
try {
    $existingRemote = git remote get-url origin 2>$null | Out-String
} catch {
    $existingRemote = $null
}

if ($existingRemote -and $existingRemote.Trim()) {
    Write-Host "Origin já existe: $existingRemote"
    if ($existingRemote.Trim() -ne $remoteUrl) {
        Write-Host "Atualizando origin para $remoteUrl"
        git remote set-url origin $remoteUrl
    }
} else {
    git remote add origin $remoteUrl
    Write-Host "Remote origin adicionado: $remoteUrl"
}

Write-Host 'Enviando branch para origin...'
git push -u origin $branchName

Write-Host 'Push concluído com sucesso!'
