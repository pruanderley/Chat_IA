"""O gerador aplica inset de 16,7% nas DUAS camadas do icone adaptativo.
Na camada de frente isso esta certo: e a zona de seguranca, o launcher
recorta as bordas em circulo, quadrado ou gota.

Na camada de FUNDO esta errado: o fundo precisa cobrir os 108dp inteiros.
Com o recuo, sobra um anel transparente — medido em 43,6% da area do
circulo — e o launcher preenche esse vazio do jeito dele. E o que fazia
a bolha turquesa parecer um borrao verde flutuando."""
import io, glob, re, sys
mudou = 0
for p in glob.glob('android/app/src/main/res/mipmap-anydpi-v26/ic_launcher*.xml'):
    s = io.open(p, encoding='utf-8').read()
    novo, n = re.subn(
        r'<background>\s*<inset android:drawable="(@[^"]+)" android:inset="[^"]*" />\s*</background>',
        r'<background android:drawable="\1" />', s, count=1)
    if n:
        io.open(p, 'w', encoding='utf-8').write(novo); mudou += 1
        print('fundo passa a cobrir tudo:', p.split('/')[-1])
if not mudou:
    print('ERRO: nao achei a camada de fundo com inset'); sys.exit(1)
