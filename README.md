# Gol do Tempo — timer visual de futebol (v1.0.0)

App web de timer visual para rotinas infantis. A bola mostra o tempo, o campo é o caminho e o gol é a conclusão.

## Como usar agora
- Abra `index.html` no navegador (Chrome, Safari, Edge). Tudo está dentro do arquivo: imagens, fontes e sons. Funciona sem internet.
- As configurações e sequências ficam salvas no próprio navegador (localStorage), sem cadastro.

## Publicar na web (instalável no tablet, offline)
1. Envie a pasta inteira (index.html, manifest.webmanifest, sw.js, ícones) para um serviço estático: GitHub Pages, Netlify (arrastar a pasta em app.netlify.com/drop) ou Vercel.
2. Abra o endereço no tablet e use "Adicionar à tela inicial". Depois do primeiro acesso, o app abre sem internet.

## Estrutura
- `index.html` — aplicativo completo (gerado).
- `sw.js` / `manifest.webmanifest` / `icon-*.png` — instalação como app e funcionamento offline quando publicado.
- `fonte/template.html` — código-fonte legível (HTML, CSS e JavaScript comentados por seção).
- `fonte/build.py` — gera o index.html embutindo fontes e imagens (`python3 build.py pwa saida/index.html`; precisa das fontes @fontsource/montserrat-alternates e @fontsource/source-sans-3 via npm).
- `fonte/personagem/` — camadas do personagem recortadas da imagem original (corpo, perna do chute, braço, bola) e os scripts de recorte.

## Trocar a arte do personagem
Para mais nitidez em telas grandes, substitua as camadas por versões em alta resolução do mesmo desenho (mesmo enquadramento 570×1167 ou proporcional) e rode o build. Os pontos de giro ficam em `template.html` (perna: 390,891; braço: 183,522).

## Detalhes técnicos
- Cronômetro por timestamps (Date.now): pausar/continuar sem perder posição; transição encadeia o tempo excedente na etapa seguinte.
- Animações num laço separado (requestAnimationFrame) que só lê o tempo — nunca o altera.
- Tela perdendo o foco: continua contando (e recupera o atraso ao voltar) ou pausa, conforme a configuração. Mantém a tela acesa durante a partida (Wake Lock, quando suportado).
- Partida interrompida (fechar/recarregar) pode ser retomada da tela inicial.
