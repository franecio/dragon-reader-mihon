# Dragon Reader Mihon (Android)

APK de um leitor de obras estilo Mihon. O app é uma WebView nativa que abre a interface
**Dragon Reader / fork Mihon**, com ícone do dragão, barra de status vermelha, botão de
configuração da URL e navegação de voltar integrada ao Android.

## Baixar e instalar

Baixe `DragonReader-Mihon.apk` na aba **Releases** (ou em `dist/` neste repositório).

```powershell
adb install -r DragonReader-Mihon.apk
```

Requisitos: Android 7.0 ou superior (API 24+), permissão `INTERNET`.

## Usar

- Ao abrir, o app carrega a URL padrão do leitor.
- Toque no botão **⚙** para trocar o endereço: cole a URL do túnel/publicação ou um IP local
  (`http://192.168.x.x:8004/mihon`). O valor fica salvo no aparelho.
- **Usar padrão** restaura a URL de fábrica.
- O botão voltar do Android volta para a página anterior dentro do app.

> O APK é cliente do servidor Dragon Reader. Sem um backend acessível, a tela inicial
> mostra o estado vazio do leitor. A URL é configurável dentro do app.

## Compilar do zero

Windows (Android SDK com plataforma 34 e build-tools 34.0.0):

```powershell
cd scripts
$env:ANDROID_SDK_ROOT = "C:\Users\<voce>\AppData\Local\Android\Sdk"
python .\build_apk.py
```

O script usa `aapt2`, `javac`, `d8`, `zipalign` e `apksigner` — sem Gradle. O build é feito
em `%TEMP%\opencode\mihon_apk_build` porque as ferramentas do SDK não abrem caminhos com
acentos. A assinatura reusa `debug.jks` (senha `android`), então Atualizar sobre uma versão
anterior funciona.

Linux/macOS: o mesmo script funciona ajustando `ANDROID_SDK_ROOT` e usando `keytool`/`d8`
do SDK instalado.

## Estrutura

```
app/                    manifesto, recursos e MainActivity.java
scripts/build_apk.py    aapt2 + javac + d8 + zipalign + apksigner
scripts/make_icon.py    gera o icone do dragao em todos os densities
dist/                   APK pronto para instalar
debug.jks               chave de assinatura reutilizada nos builds
```

## Nota de build

Os callbacks de `MainActivity` são classes nomeadas (`WebClient`, `ChromeClient`,
`SettingsClick`, `SaveUrl`, `DefaultUrl`) porque o `d8` do build-tools 34.0.0 falha com
classes anônimas geradas pelo javac 21.

## Relação com o ecossistema Mihon

Este APK é um cliente leve inspirado na interface do **Mihon** e no padrão de distribuição do
[**Nox**](https://github.com/ProjectNox-org/nox-app) (fork unificado construído sobre Yomotsu).
Diferente do Nox — que é nativo em Kotlin, multi-ABI e inclui mangá, anime e novel — o Dragon
Reader Mihon é um APK universal que abre o leitor Dragon Reader numa WebView. Nomes e marcas
Mihon, Yomotsu e Nox pertencem aos respectivos projetos; este repositório não é distribuição
oficial de nenhum deles.

## Licença

MIT. Veja `LICENSE`.
