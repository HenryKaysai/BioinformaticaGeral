# Guia de figuras — Tarefa 4 (XR de *C. tenuis* / NAD⁺, PDB 1MI3)

Oito figuras, na ordem da apresentação. Cada bloco traz: **o que mostra**, **os comandos** e **o que dizer** (a leitura biológica/metodológica). Blocos sem marcação = linha de comando do **ChimeraX**; blocos `bash` = terminal.

---

## Receita de qualidade (rode uma vez por sessão do ChimeraX)

```
set bgColor white
```

```
lighting soft
```

```
graphics silhouettes true width 1.5
```

Para salvar, sempre com supersampling (a imagem sai nítida para projeção):

```
save figures/NOME.png width 2400 supersample 3
```

Dicas rápidas: `view <spec>` enquadra; `turn y 90` gira 90° em torno de y; `label <spec> residues text "{0.name}{0.number}"` rotula; `label size 32` aumenta a fonte; `hide ~sel atoms` limpa o excesso.

---

## F1 — O enovelamento: onde o cofator se liga

**Mostra:** a subunidade inteira em cartoon com o NAD em bastão, para situar o espectador.

```
close all
```

```
open 1mi3
```

```
delete ~/A
```

```
delete solvent
```

```
hide atoms
```

```
show cartoon
```

```
show /A:1350 atoms
```

```
style /A:1350 stick
```

```
color /A gray(200)
```

```
color /A:1350 byhetero
```

```
color /A:1350@C* gold
```

```
view
```

```
save figures/F1_fold_global.png width 2400 supersample 3
```

**O que dizer:** a xilose redutase é um **aldo-ceto redutase (AKR2B5)**, família que compartilha o enovelamento em barril (β/α)₈. O cofator se liga numa fenda na face C-terminal do barril — a mesma arquitetura da aldose redutase humana. Isso ancora o sistema: não é uma proteína exótica, é um membro de uma família muito estudada, e o que você vai mostrar sobre especificidade de cofator vale para toda ela.

---

## F2 — O sítio ativo e seus dois sub-sítios

**Mostra:** o NAD com os resíduos de contato rotulados, separando **catálise** de **reconhecimento**.

```
close all
```

```
open 1mi3
```

```
delete ~/A
```

```
delete solvent
```

```
hide atoms
```

```
show cartoon
```

```
transparency 70 target c
```

```
show /A:1350 atoms
```

```
style /A:1350 stick
```

```
color /A:1350 byhetero
```

```
color /A:1350@C* gold
```

```
show /A:47,52,81,114,227,276,284 atoms
```

```
style /A:47,52,81,114,227,276,284 stick
```

```
color /A:47,52,81,114 byhetero
```

```
color /A:47,52,81,114@C* dodger blue
```

```
color /A:227,276,284 byhetero
```

```
color /A:227,276,284@C* tomato
```

```
label /A:47,52,81,114,227,276,284 residues text "{0.name}{0.number}"
```

```
label size 32
```

```
hbonds /A:1350 restrict cross reveal false color magenta dashes 6
```

```
view /A:1350
```

```
save figures/F2_sitio_subsitios.png width 2400 supersample 3
```

**O que dizer:** o sítio tem **dois sub-sítios com funções distintas**. Em azul, a **tétrade catalítica dos AKRs** — Asp47, Tyr52, Lys81, His114 — que fica no lado da **nicotinamida**, onde ocorre a transferência do hidreto para a xilose. Em vermelho, o lado da **adenosina** — Glu227, Asn276, Asn284 — que não participa da catálise: ele **reconhece o cofator** e decide se a enzima prefere NADH ou NADPH. Essa separação espacial é o que torna possível engenheirar especificidade sem destruir a atividade catalítica.

Números para citar: **29 resíduos** a ≤4.5 Å, **141 contatos** de van der Waals, **17 ligações de hidrogênio** (detectadas com `hbonds` do ChimeraX, critério padrão; o número muda conforme o critério/ferramenta, então cite a ferramenta).

---

## F3 — O sítio é fechado (forma holo)

**Mostra:** superfície semitransparente com o NAD encapsulado.

```
hide atoms
```

```
show /A:1350 atoms
```

```
style /A:1350 stick
```

```
surface /A & protein
```

```
transparency 65 target s
```

```
color /A & protein gray(180) target s
```

```
view /A:1350
```

```
save figures/F3_sitio_fechado.png width 2400 supersample 3
```

```
measure buriedarea /A:1350 /A & protein
```

**O que dizer:** não há abertura visível por onde o cofator entraria — esta é a forma **holo, fechada**: nos AKRs uma alça se fecha sobre o cofator depois da ligação (a forma apo existe, `1JEZ`). Duas consequências: (i) o receptor rígido é uma aproximação razoável **aqui**, porque a estrutura já é o estado ligado; (ii) o reconhecimento que você testou é o modelo **chave-fechadura** num sítio pré-formado. Antecipe a pergunta óbvia: o docking não simula a entrada do ligante, ele gera poses dentro da caixa — a ausência de túnel é irrelevante para o algoritmo.

---

## F4 — Glu227 e a origem do desbalanço redox ★

**Mostra:** o zoom que justifica a escolha do resíduo flexível e amarra o trabalho ao tema biológico.

```
close all
```

```
open 1mi3
```

```
delete ~/A
```

```
delete solvent
```

```
hide atoms
```

```
show /A:1350 atoms
```

```
style /A:1350 stick
```

```
color /A:1350 byhetero
```

```
color /A:1350@C* gold
```

```
show /A:227,276,274 atoms
```

```
style /A:227,276,274 stick
```

```
color /A:227,276,274 byhetero
```

```
label /A:227,276,274 residues text "{0.name}{0.number}"
```

```
label size 36
```

```
hbonds /A:227,276 restrict /A:1350 reveal true color magenta dashes 6 showDist true
```

```
view /A:227
```

```
save figures/F4_glu227_especificidade.png width 2400 supersample 3
```

**O que dizer (o slide mais importante da parte biológica):** o Glu227 faz **duas pontes de hidrogênio** com as hidroxilas **2′ e 3′ da ribose da adenosina** (OE1–O3B **2.55 Å** e OE2–O2B **2.65 Å**), duas das mais curtas do sítio; a Asn276 (ND2–O2B, 2.86 Å) completa o reconhecimento da mesma ribose. Essa é exatamente a posição que, no **NADP⁺, carrega o 2′-fosfato** — um carboxilato não pode coexistir com um fosfato ali por repulsão eletrostática, então **essa cadeia lateral precisa se reorganizar para a enzima usar NADPH**.

É aí que está o problema biotecnológico: a XR prefere NADPH, a xilitol desidrogenase seguinte usa NAD⁺, e esse descasamento gera o **desbalanço redox** que acumula xilitol e limita a fermentação de xilose em *S. cerevisiae* recombinante. Resíduos desse sub-sítio são alvo clássico de engenharia de cofator.

E aproveite para mostrar o raciocínio metodológico: **Lys274 parecia o candidato óbvio** (determinante de especificidade conhecido, com mutantes K274R no PDB), **mas liga o NAD apenas pelo N da cadeia principal** — e o `--flex` do Vina move só cadeias laterais. Flexibilizá-la não mudaria nada. Escolher o resíduo exigiu olhar *qual átomo* faz a interação, não só *qual resíduo*.

---

## F5 — Redocking bem-sucedido

**Mostra:** pose cristalográfica (amarelo) sobreposta à melhor pose docada (ciano).

```
close all
```

```
open prep/1mi3_receptorH.pdb
```

```
open prep/1mi3_ligand.sdf
```

```
open docking/out/vina_flex_seed2.sdf
```

```
info models
```

> Se o SDF multi-pose abrir como submodelos (`#3.1`, `#3.2`…), use `#3.1` abaixo; se abrir como um modelo com vários *coordsets*, rode `coordset #3 1` e use `#3`.

```
hide #1 atoms
```

```
show #1 cartoon
```

```
transparency 80 target c
```

```
style #2,3 stick
```

```
color #2 gold
```

```
color #3.1 cyan
```

```
view #2
```

```
save figures/F5_redocking_ok.png width 2400 supersample 3
```

**O que dizer:** `vina/flex` recuperou a pose cristalográfica em **5/5 corridas**, com RMSD de **0.36–0.66 Å** — uma ordem de grandeza abaixo do critério de sucesso (2 Å). Isso contraria a expectativa inicial de que um cofator com **17 torsões ativas** quebraria a busca. A explicação é a F3: o sítio é tão enterrado que a **complementaridade de forma elimina poses erradas antes que elas compitam**, substituindo parte do trabalho da busca. Lição: a dificuldade de um docking não depende só do ligante, mas da combinação **ligante × sítio**.

Dado de reforço: no modo **rígido**, nem com `--energy_range 10` apareceu uma segunda pose — **não existe colocação alternativa do NAD naquele bolsão dentro de 10 kcal/mol**.

---

## F6 — A falha do Vinardo: pose errada vs. pose correta ★

**Mostra:** a pose que o `vinardo/flex` elegeu em primeiro lugar na semente 1 (salmão, RMSD **13.06 Å**), a pose correta que ficou em rank 2 (ciano, **1.38 Å**) e o cristal (ouro; adenina em azul, nicotinamida em vermelho).

Script pronto: `scripts/F6.cxc` (`open scripts/F6.cxc` no ChimeraX). Pontos importantes do método:

- o SDF multi-pose abre como grupo `#3` com submodelos `#3.1`, `#3.2`…; esconda os demais com `hide #3.3-99 models`;
- os nomes de átomo do CCD (`N1A`, `N1N`…) só existem em `prep/1mi3_ligand_xtal.pdb`, **não** nos SDFs; por isso o cristal vem desse PDB;
- `transparency` deve vir **depois** de qualquer `color`, senão a cor reinicia a opacidade.

**O que a figura mostra:** o NAD é **pseudo-simétrico** (dois nucleotídeos unidos por um pirofosfato), e a hipótese clássica seria a adenina ocupar o sub-sítio da nicotinamida e vice-versa. **Não é o que acontece aqui:** na pose salmão a **nicotinamida está no lugar certo** e é a **adenosina que fica dobrada para fora do sítio**. A falha é de outra natureza que não a inversão de pontas.

**O que dizer:** esta é a falha mais instrutiva do conjunto. Na semente 1, a pose correta (1.38 Å) ficou em **rank 2**, perdendo para esta (13.06 Å) por **0.007 kcal/mol** — sete milésimos. A busca **encontrou** a resposta; a **função de escore não soube reconhecê-la**. É a distinção entre os dois componentes do docking tornada visível. Como a nicotinamida (extremidade catalítica) está bem posicionada nas duas poses, o que o Vinardo não consegue penalizar é a perda dos contatos do lado da adenosina — o sub-sítio de reconhecimento da F2.

---

## F7 — O Glu227 flexibilizado

**Mostra:** a cadeia lateral do Glu227 docada (ciano) contra a cristalográfica (ouro), com o NAD ao fundo. Script pronto: `scripts/F7.cxc`. Observação: o PDBQT tem 13 poses; mostre só a primeira e só o resíduo `GLU` flexível (`#2.1:GLU`), senão aparecem todas as poses do ligante.

```bash
mk_export.py --help | grep -iE "pdb|flex"
```

Se houver opção de escrever a parte flexível em PDB, use-a; caso contrário, abra o PDBQT de saída diretamente:

```
close all
```

```
open 1mi3
```

```
delete ~/A
```

```
delete solvent
```

```
open docking/out/vina_flexres_seed1.pdbqt format pdb
```

```
hide atoms
```

```
show /A:227 atoms
```

```
style stick
```

```
color /A:227 byhetero
```

```
view /A:227
```

```
save figures/F7_glu227_rotamero.png width 2400 supersample 3
```

**O que dizer:** flexibilizar o Glu227 melhorou **três** métricas em relação à mesma condição com receptor rígido: RMSD médio 0.478 → **0.390 Å**, amplitude entre sementes (máx − mín) 0.297 → **0.047 Å**; em desvio-padrão, 0.154 → **0.018 Å** (≈ 8× mais reprodutível) e o gap de discriminação 0.79 → **1.32 kcal/mol**. Se o rotâmero **mudou pouco**, a conclusão é coerente com a F3: o sítio já estava otimizado para o cofator (forma holo), e o ganho veio de um relaxamento local que removia um atrito estérico variável entre corridas. É **encaixe induzido em escala modesta** — e, contra a intuição de que mais graus de liberdade pioram a busca, aqui a flexibilização localizada num sítio restritivo **ajudou**.

---

## F8 — Os gráficos quantitativos (versão corrigida)

As figuras antigas tinham dois problemas: no funil, o ponto de −21 kcal/mol do `vina/rigid` esticava o eixo y e comprimia a região informativa (por isso o modo rígido é **omitido** do funil); no top-N, a legenda cobria uma barra e faltava indicar que as condições rígidas têm **uma pose só**. O script corrigido está em `scripts/08_graficos_v2.py` (rode `python3 scripts/08_graficos_v2.py` a partir de `tarefa-4/`). Trechos que diferem da versão anterior: `groupby(...)["rank_melhor_rmsd"].apply(lambda x: (x <= N).sum())` (compatível com pandas recentes) e o filtro `d["mode"] != "rigid"` no painel B.

**O que dizer em cada painel:**

- **F8a (acerto):** as barras das condições **rígidas são degeneradas** — com uma pose só por corrida, "a melhor está no top-1" é verdade por construção. Diga isso explicitamente; o que essa condição demonstra é que a preparação está correta e que o sítio admite um único encaixe. O contraste real está em `vinardo/flex`: **2/5** no top-1 contra 5/5 de todas as condições com `vina`.
- **F8b (funil):** com a **mesma busca** e o **mesmo esforço**, o `vina` mostra um funil limpo (as poses quase-nativas têm claramente as melhores energias). No `vinardo` o funil existe, mas é **ruidoso**: as poses de menor energia ainda são as quase-nativas (~0.5 Å), porém em 3 das 5 corridas uma pose errada (RMSD 9–13 Å) fica com energia praticamente igual à da correta (gap de 0.40 kcal/mol) e assume o rank 1. O rígido fica fora porque tem uma pose só. Eixos separados porque as escalas das duas funções **não são comparáveis**.
- **F8c (gap):** a métrica que resume tudo num número — `vina/flexres` **1.32** > `vina/flex` **0.79** > `vinardo/flex` **0.40** kcal/mol, exatamente a ordem do desempenho. E 0.40 kcal/mol é **menor que a incerteza típica de uma função de escore empírica** (1–2 kcal/mol): nessa margem, quem fica em primeiro lugar é decidido pelo ruído da busca.

---

## Armadilha a não cometer em nenhum slide

**Nunca compare as energias de `rigid` com as de `flex`.** O Vina normaliza a afinidade pelo número de torsões ativas (≈ dividir por `1 + 0.0585 × N`), então o escore do ligante flexível é dividido por ~1.99 e o do rígido por 1. Os −21 kcal/mol do `vina/rigid` contra os −12 do `vina/flex` são **artefato de escala**, não ligação mais forte — desfeita a normalização, o flexível fica em ~−24. A comparação rígido vs. flexível se faz **por RMSD**. O mesmo vale entre `vina` e `vinardo`, que têm escalas diferentes por construção.

---

## Checklist final

| Figura | Arquivo | Mensagem em uma frase |
|---|---|---|
| F1 | `F1_fold_global.png` | enovelamento AKR, cofator na fenda C-terminal do barril |
| F2 | `F2_sitio_subsitios.png` | dois sub-sítios: catálise (nicotinamida) e reconhecimento (adenosina) |
| F3 | `F3_sitio_fechado.png` | forma holo fechada → chave-fechadura, receptor rígido justificado |
| F4 ★ | `F4_glu227_especificidade.png` | Glu227 vs. 2′-fosfato do NADP = origem do desbalanço redox |
| F5 | `F5_redocking_ok.png` | 5/5 com 0.36–0.66 Å: o sítio fechado compensa as 17 torsões |
| F6 ★ | `F6_pose_errada.png` | busca acertou, escore errou por 0.007 kcal/mol; nicotinamida no lugar, adenosina dobrada para fora (não é inversão) |
| F7 | `F7_glu227_rotamero.png` | encaixe induzido modesto: +reprodutibilidade, +discriminação |
| F8 | `F8a/b/c` | as três métricas quantitativas |

Arquivos antigos em `figures/` (`01_acerto_topN.png`, `02_energia_vs_rmsd.png`, `03_rmsd_top1_por_semente.png` e o print `Screenshot from 2026-12-04 14-06-37.png`) não são usados nos slides; descarte-os ou ignore-os.

Todas as figuras F1–F7 são reproduzíveis sem interface: `chimerax --offscreen --exit scripts/Fx.cxc` (ou `open scripts/all.cxc` dentro do ChimeraX).
