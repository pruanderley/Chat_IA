# Chat PC — aplicativo Android

O mesmo app do GitHub Pages, empacotado como APK com Capacitor. A diferença
não é só o ícone na tela inicial: o APK carrega a interface de dentro do
próprio aparelho e **consegue falar http com o seu PC na rede de casa**, o
que o navegador bloqueia.

## Como montar

Não precisa de Android Studio nem de nada instalado. O build roda no
GitHub Actions.

- **Automático:** qualquer mudança em `index.html`, `vendor/`, `manifest.json`
  ou `sw.js` dispara o build sozinho.
- **Na mão:** aba **Actions** → *Montar APK* → **Run workflow**.

Ao terminar, o APK aparece em dois lugares:

| Onde | Para quem |
|---|---|
| **Releases** | link direto, funciona sem conta no GitHub |
| Actions → artefato `ChatPC-apk` | só baixa estando logado |

## Como instalar

Baixe o `.apk` pelo celular e abra. O Android vai pedir para permitir
instalação de **fontes desconhecidas** — é esperado, porque o pacote não
veio da Play Store. É um build de depuração, assinado com a chave padrão
de debug: serve para você e para quem você mandar, não para publicar na
loja.

## IMPORTANTE: libere o CORS antes de usar

Dentro do APK a página roda na origem `http://localhost`. O `opencode serve`
só responde a origens que você autorizou, então **sem esta liberação o app
abre, conecta e não recebe nada**.

Nos seus `.bat`, a linha do opencode precisa ter também:

```
--cors http://localhost
```

Os `.bat` atualizados vão junto com este arquivo na conversa. Sem isso o
sintoma é enganoso: parece problema de rede ou de senha, e não é.

## Em casa, dispense o túnel

Com o celular no mesmo wi-fi do PC, aponte o app direto para o computador,
em Ajustes → Servidor OpenCode:

```
http://IP-DO-SEU-PC:4096
```

O IP aparece rodando `ipconfig` no PC. Assim some a dependência da
Cloudflare, a resposta fica mais rápida e não gasta internet. Fora de casa,
volte para a URL `https` do túnel — é para isso que ela existe.

Isso só funciona por causa do `android-res/xml/network_security_config.xml`:
desde o Android 9 o sistema bloqueia http em texto puro, e esse arquivo abre
a exceção. O arquivo explica por dentro o que isso significa.

## Para atualizar o app depois

1. Suba o `index.html` novo neste repositório
2. O build dispara sozinho
3. Baixe o APK novo na aba Releases e instale por cima

A versão instalada **não** se atualiza sozinha: os arquivos moram dentro do
pacote, que é justamente o que faz a interface abrir instantânea e funcionar
sem internet.

## O que é cada arquivo

| Arquivo | Para que serve |
|---|---|
| `capacitor.config.json` | nome, id do pacote e o `androidScheme: http` |
| `package.json` | versões do Capacitor fixadas |
| `assets/icon.png` | ícone de origem, 1024×1024 |
| `android-res/xml/` | permissão de http na rede local |
| `.github/workflows/apk.yml` | o build |

As versões no `package.json` estão **fixadas de propósito** (Capacitor 8.7.2).
É a combinação que a documentação dá como testada: JDK 21, AGP 8.13.0,
Gradle 8.14.3, compileSdk 36, minSdk 24. Trocar uma peça sozinha é a causa
mais comum de build quebrado.

> Não existe `assets/splash.png`, e isso é intencional: com ele presente sem
> o plugin de splash configurado, o build quebra. As telas de abertura são
> derivadas do ícone durante o build.
