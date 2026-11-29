# Publica o repositorio e anexa o APK em um Release.
# Uso: .\publicar_no_github.ps1 -User SEU_USUARIO -Repo dragon-reader-mihon
param(
    [Parameter(Mandatory=$true)][string]$User,
    [string]$Repo = "dragon-reader-mihon"
)

Set-Location $PSScriptRoot
if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
    throw "Instale o GitHub CLI: https://cli.github.com"
}
gh auth status

git remote remove origin -ErrorAction SilentlyContinue
git remote add origin "https://github.com/$User/$Repo.git"
git branch -M main
git push -u -f origin main

gh repo edit "$User/$Repo" --description "APK Android do leitor Dragon Reader estilo Mihon" --add-topic android --add-topic manga-reader --add-topic apk
gh release create v1.0.0 dist\DragonReader-Mihon.apk --title "v1.0.0" --notes "APK assinado, Android 7.0+ (API 24+). Configure a URL pelo botao de engrenagem dentro do app."
