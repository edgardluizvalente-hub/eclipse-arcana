"""Reaplica a correção do som e o login em uma nova versão do jogo.
Uso: python3 -I aplica.py caminho/do/index.html"""
import os, re, sys
p = sys.argv[1]
s = open(p, encoding='utf-8', newline='').read()
a = "const novo = !this.c; if (this.c && this.c.state === 'interrupted') this.c.resume().catch(() => {}); iniciaSint.call(this); if (!novo || !this.c) return;"
b = "if (this.c && this.c.state === 'interrupted') this.c.resume().catch(() => {}); iniciaSint.call(this); if (!this.c || this.gm2) return;"
c = "atualiza(e) { const c = this.c; if (!c || c.state !== 'running') return;"
d = c + " if (!this.ecoG) { this.inicia(); if (!this.ecoG) return; }"
if d not in s:
    assert s.count(c) == 1, 'trecho do som mudou'
    s = s.replace(c, d)
if b not in s:
    assert s.count(a) == 1, 'trecho do som mudou'
    s = s.replace(a, b)
for nome in ('function juntaNuvem', 'async function ligaNuvem', 'function atualizaTitulo', 'function recebe', 'id="titulo"'):
    assert nome in s, 'não achei: ' + nome
s = re.sub(r'<!-- EA-LOGIN inicio -->.*?<!-- EA-LOGIN fim -->\n?', '', s, flags=re.S)
bloco = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'login.html'), encoding='utf-8').read()
i = s.rfind('</body>')
s = s[:i] + bloco + s[i:] if i >= 0 else s + '\n' + bloco
open(p, 'w', encoding='utf-8', newline='').write(s)
print('aplicado')
