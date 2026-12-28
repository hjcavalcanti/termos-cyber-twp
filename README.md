# Termos de cyber para o tradutor TWP

Lista de termos de cibersegurança que devem continuar em inglês quando a página é traduzida
para o português: Blue Team, SIEM, firewall, phishing, false positive e outros.

Funciona com a extensão [TWP - Translate Web Pages](https://addons.mozilla.org/firefox/addon/traduzir-paginas-web/) no Firefox.

## Como usar

1. Baixe o arquivo `termos-cyber.txt`.
2. Abra as configurações do TWP e entre em **Storage**.
3. Clique em **Restore from file**, escolha o arquivo e confirme.
4. Recarregue a página que você quer ler.

O arquivo só altera o dicionário. As outras configurações continuam iguais.
**Atenção:** se você já tem palavras no dicionário do TWP, elas são substituídas por esta lista.

## Como mudar a lista

Edite `gerar.py`, rode `python3 gerar.py` e carregue o arquivo de novo.

- `MANTER`: termos que ficam em inglês.
- `TROCAR`: termos que o tradutor erra, com a tradução certa.

## Limites conhecidos

Em frases muito curtas, o Google às vezes apaga um termo protegido. Se uma frase parecer incompleta,
veja o original e acrescente a expressão inteira em `MANTER`.

As flags (`THM{...}`) ainda podem ser traduzidas. Copie pelo botão da página ou no texto original.
