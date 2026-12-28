"""Gera todos os icones do projeto a partir de uma unica fonte.

O desenho e o mesmo do favicon do index.html e do manifest.json:
fundo terracota #d97359, bolha de conversa branca.

Antes havia duas familias convivendo — os PNG em escuro+turquesa e o
SVG do manifest em terracota+branco. O launcher mostrava uma, a aba do
navegador mostrava outra.

Rode:  python3 android-res/gerar-icones.py
"""
import subprocess, io, os
from PIL import Image

FUNDO  = '#d97359'
TRACO  = '#ffffff'
BOLHA  = ('M384 290a34 34 0 0 1-34 34H176l-64 64V156a34 34 0 0 1 34-34'
          'h204a34 34 0 0 1 34 34z')

def _svg(fundo, esc, raio=None):
    d = (512 - 512*esc) / 2
    if fundo is None:      f = ''
    elif raio is None:     f = '<rect width="512" height="512" fill="%s"/>' % fundo
    else:                  f = '<rect width="512" height="512" rx="%d" fill="%s"/>' % (raio, fundo)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">' + f +
            '<g transform="translate(%.1f,%.1f) scale(%.3f)">' % (d, d, esc) +
            '<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" '
            'stroke-linecap="round" stroke-linejoin="round"/></g></svg>'
            % (BOLHA, TRACO, 32/esc))

def gerar(saida, lado, fundo, esc, raio=None):
    io.open('/tmp/_i.svg', 'w').write(_svg(fundo, esc, raio))
    subprocess.run(['rsvg-convert','-w',str(lado),'-h',str(lado),
                    '/tmp/_i.svg','-o',saida], check=True)
    print('  %-30s %sx%s' % (saida, lado, lado))

# --- web / PWA: canto arredondado, como o favicon ---
gerar('icon-192.png',           192, FUNDO, 1.0, 112)
gerar('icon-512.png',           512, FUNDO, 1.0, 112)
# --- maskable: sangra ate a borda e a arte encolhe para caber no recorte ---
gerar('icon-maskable-512.png',  512, FUNDO, 0.62)
# --- iOS aplica a propria mascara, entao vai sem canto ---
gerar('apple-touch-icon.png',   180, FUNDO, 1.0)
# --- Android: as duas camadas do icone adaptativo, separadas ---
os.makedirs('assets', exist_ok=True)
gerar('assets/icon.png',            1024, FUNDO, 1.0)
gerar('assets/icon-foreground.png', 1024, None,  1.65)   # so a bolha, transparente
Image.new('RGBA', (1024,1024), FUNDO).save('assets/icon-background.png')
print('  %-30s 1024x1024' % 'assets/icon-background.png')
