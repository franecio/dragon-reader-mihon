## Dragon Reader Mihon 1.0.0

### 🇧🇷 Português (Brasil)

Primeira versão distribuída do APK leitor estilo Mihon.

### ✨ Novidades

- Interface **Mihon** em WebView nativa: Explorar, Biblioteca, Atualizações, Histórico e Mais.
- Leitor em tela cheia com página única, contínuo/webtoon, direção LTR/RTL, zoom e slider.
- Catálogo de extensões com 2932 fontes em 100+ idiomas; seis fontes pt-BR ativas por padrão.
- Biblioteca com categorias, progresso de capítulo/página, indicador de não lidos e download local.
- Tema preto e vermelho e tema claro; logotipo do dragão no topo.
- Configuração da URL dentro do app (⚙): túnel público ou IP local, com restauração para o padrão.
- Botão voltar do Android integrado ao histórico da WebView.
- APK universal (todas as arquiteturas), assinado V1+V2, Android 7.0+ (API 24+).

### 🔧 Detalhes técnicos

- Build reprodutível sem Gradle: `aapt2` → `javac` → `d8` → `zipalign` → `apksigner`.
- Keystore versionado reutilizado entre builds, preservando a assinatura nas atualizações.
- Workflow GitHub Actions incluído para gerar o APK na nuvem.

### 📥 Instalar

Baixe `DragonReader-Mihon.apk`, permita fontes desconhecidas e instale.
Se houver versão anterior com outra chave, desinstale antes.

Hash SHA-256 em `SHA256SUMS.txt`.
