# Frente 3A · Intervenções controladas de deslocamento e PSF no treino `A0_raw_gri` verificado (`6.572` fontes)

Diário científico de 16/12/2026 (execução da Frente 3A após `D024` em [docs/DECISOES.md](../../docs/DECISOES.md)). Avalia, sobre o mesmo conjunto linear verificado por identidade ([trackb_verified_gri_dataset_v1](../trackb_verified_gri_dataset_v1/metadata.json): `4.727` treino, `1.184` validação, `661` teste; `924` HETDEX selado) e com as mesmas 3 sementes (`20261216`, `20261217`, `20261218`), se intervenções de aumentação no treino reduzem os vieses estruturais C1.5 (`d8`, `r+ ref vs A`, `rs150_eq`) sem degradar o desempenho interno nem a recuperação externa HETDEX. Todos os checkpoints e tabelas permanecem fora do Git conforme [PUBLICATION_BOUNDARY.md](../../docs/PUBLICATION_BOUNDARY.md).

## Síntese — Fato, Inferência e Decisão

**Fato.**
1. **Desempenho interno (`n = 661`, média ± DP de 3 sementes) e externo HETDEX (`n = 924`, voto majoritário + média ± DP):**
   - `baseline` ([cnn_a0_verified](../trackb_color_vs_morphology_v1/README.md)): `Acc = 0,7423 ± 0,0132`, `Prec = 0,7184 ± 0,0197`, `Rec = 0,7996 ± 0,0076`, `F1 = 0,7566 ± 0,0078`, `ROC AUC = 0,8299 ± 0,0078`, `HETDEX 924 = 78,28% ± 4,57%` (`voto = 723/924 = 78,25%`; `z ≥ 3 = 54,75%`).
   - `shift_rot_aug` (simetria `D4` + deslocamento `[-4, +4] px` com bordas preenchidas por ruído de céu do próprio recorte): eleva `F1` interno para **`0,7646 ± 0,0032`** (`Prec = 0,7467`), mantém `ROC AUC = 0,8301 ± 0,0027`, mas **reduz `HETDEX 924` para `71,93% ± 2,97%`** (`voto = 662/924 = 71,65%`, `Δ = −6,60 pp`, IC95% `[−8,66, −4,55]`, `McNemar p = 2,72e-10`; `z ≥ 3 = 46,36%`).
   - `psf_blur_aug` (convolução gaussiana em espaço linear, 75% dos recortes, metade isotrópica `σ ∈ [0,3, 1,8] px` e metade diferencial por banda `σ_b ∈ [0,3, 1,5] px`): `F1 = 0,7632 ± 0,0112`, `ROC AUC = 0,8316 ± 0,0053`, **`HETDEX 924 = 74,42% ± 0,69%`** (`voto = 688/924 = 74,46%`, `Δ = −3,79 pp`, IC95% `[−5,30, −2,27]`, `p = 2,06e-06`).
   - `shift_plus_psf_aug` (Fator PSF seguido de `D4` + deslocamento): `F1 = 0,7657 ± 0,0045` (`Prec = 0,7388`), `ROC AUC = 0,8290 ± 0,0061`, `HETDEX 924 = 75,65% ± 2,87%` (`voto = 705/924 = 76,30%`, `Δ = −1,95 pp`, IC95% `[−3,79, −0,11]`, `p = 0,0474`).
2. **Impacto contrafactual C1.5 (`n = 261` pares primários `g+`-only em [frente3a_c15_comparison.csv](frente3a_c15_comparison.csv)):**
   - **Descentramento (`g − d8`, `1,20″`):** a aumentação espacial `[-4, +4] px` **não reduziu** o viés `d8`. Em HETDEX (`ref` / `A`), `g − d8` foi `9,77 / 10,76 pp` no `baseline`, `10,70 / 9,77 pp` em `shift_rot_aug`, `10,44 / 11,24 pp` em `psf_blur_aug` e `10,09 / 10,03 pp` em `shift_plus_psf_aug` (controles: `8,97–11,72 pp`). Em `d2` e `d4`, todos os braços mantiveram degradação semelhante (`0,51–1,09 pp` e `2,01–3,77 pp`).
   - **Assimetria `ref` vs `A` em `r+`:** em vez de fechar o hiato `(g − r)_A − (g − r)_ref`, o borrão diferencial/PSF e a combinação `shift_plus_psf_aug` **aprofundaram a resposta espúria a `ref r+` em HETDEX**: `g − r (ref)` caiu de `+13,54 ± 0,80 pp` (`baseline`) para `+6,77 ± 7,97 pp` (`shift_rot_aug`), `+6,39 ± 1,81 pp` (`psf_blur_aug`) e **`+0,89 ± 1,97 pp`** (`shift_plus_psf_aug`), elevando o hiato `ref_vs_A_r_gap` de **`+10,98 ± 2,69 pp`** (`baseline`) para `+15,84 ± 7,39 pp`, `+14,30 ± 3,56 pp` e **`+21,07 ± 1,76 pp`**, respectivamente. Nos controles pareados, `shift_plus_psf_aug` também introduziu hiato de `+10,34 ± 2,33 pp` (vs `-0,26`, `+0,51` e `0,00 pp` nos demais braços).
   - **Compacticidade (`g − rs150_eq`) e ruído (`rms_psf_g − off`):** a penalização de halos estendidos permaneceu entre `+11,88` e `+15,20 pp` em todos os braços (`13,67 / 11,88 pp` `baseline` vs `13,03 / 12,64 pp` `shift_plus_psf_aug` em HETDEX `ref`/`A`). O controle de ruído de média zero permaneceu neutro (`-0,72` a `+1,32 pp` em torno de `off`).

**Inferência.**
- Os ganhos leves de `F1` interno (`+0,65` a `+0,90 pp`) vêm de um aumento de precisão interna (`0,7184 → 0,7388–0,7467`) acompanhado de menor recall interno e **redução significativa da recuperação externa no HETDEX** (`−1,95` a `−6,60 pp`).
- Aumentação de dados no espaço de entrada (`±4 px` e PSF gaussiana `0,3–1,8 px`) **não corrige** as sensibilidades estruturais medidas pela bateria C1.5 nesta arquitetura CNN (`Conv(5×5) -> Pool -> Conv(5×5) -> Pool -> Flatten -> Dense(128)`):
  - `Flatten()` fixa pesos espaciais absolutos por coordenada; deslocamentos até `±4 px` não tornam a rede invariante a deslocamentos de `±8 px` (`d8`) nem à perda de fluxo na borda.
  - Convolver o conjunto de treino com PSF diferencial por banda faz com que estrutura estreita/nativa em `r+` (`ref`) passe a disparar positivos quase tanto quanto `g+` (`g − r = +0,89 pp` em `shift_plus_psf_aug`), dobrando o acoplamento `ref` vs `A`.

**Decisão.**
- **Não promover** `shift_rot_aug`, `psf_blur_aug` ou `shift_plus_psf_aug` sobre a referência `cnn_a0_verified` (`A0_raw_gri`). Manter `cnn_a0_verified` como baseline limpo da representação linear verificada e preservar este resultado negativo/restritivo em [frente3a_summary.json](frente3a_summary.json) e `D025` em [docs/DECISOES.md](../../docs/DECISOES.md).
- Qualquer avanço futuro em Track B broadband deve testar **arquitetura invariante à translação/rotação + separação explícita de fluxos integrados vs morfologia** (conforme evidência da Frente 3B) ou dados espectroscópicos/estreitos dedicados, e não mais aumentações ad-hoc sobre a CNN com `Flatten()`.

## Tabela comparativa: Desempenho (`661` teste; `924` HETDEX) e C1.5 (`261` pares HETDEX)

| Braço (3 sementes) | Test F1 (`661`) | ROC AUC (`661`) | HETDEX `924` (voto) | Δ voto vs base `[IC95%]` (`p`) | HETDEX `g−off` (`ref`/`A`) | HETDEX `g−r` (`ref` / `A`) | Hiato `\|A−ref\|` em `r+` | HETDEX `g−d8` (`ref`/`A`) | HETDEX `g−rs150_eq` (`ref`/`A`) |
|---|---|---|---|---|---|---|---|---|---|
| **`baseline`** | `0,7566 ± 0,0078` | `0,8299` | `78,28%` (`78,25%`) | `—` | `+22,35 / +19,92` | `+13,54 / +24,52` | `+10,98 ± 2,69 pp` | `+9,77 / +10,76` | `+13,67 / +11,88` |
| `shift_rot_aug` | `0,7646 ± 0,0032` | `0,8301` | `71,93%` (`71,65%`) | `−6,60 pp` `[−8,66, −4,55]` (`2,7e-10`) | `+23,12 / +21,84` | `+6,77 / +22,61` | `+15,84 ± 7,39 pp` | `+10,70 / +9,77` | `+15,20 / +13,03` |
| `psf_blur_aug` | `0,7632 ± 0,0112` | `0,8316` | `74,42%` (`74,46%`) | `−3,79 pp` `[−5,30, −2,27]` (`2,1e-06`) | `+23,24 / +21,33` | `+6,39 / +20,69` | `+14,30 ± 3,56 pp` | `+10,44 / +11,24` | `+14,69 / +12,39` |
| `shift_plus_psf_aug` | `0,7657 ± 0,0045` | `0,8290` | `75,65%` (`76,30%`) | `−1,95 pp` `[−3,79, −0,11]` (`0,0474`) | `+21,84 / +21,71` | `+0,89 / +21,97` | `+21,07 ± 1,76 pp` | `+10,09 / +10,03` | `+13,03 / +12,64` |

## Figura inspecionada

![Intervenções Frente 3A](frente3a_interventions.png)

## Limitações

- As aumentações testaram uma única parametrização por fator (`±4 px` inteiros para deslocamento, `σ ∈ [0,3, 1,8] px` gaussiano em 75% das imagens para PSF) e mantiveram fixa a arquitetura histórica (`Flatten -> Dense(128)`) e o critério de seleção por `val_loss`.
- Como nas etapas anteriores, o conjunto externo HETDEX (`924`) contém apenas positivos espectroscópicos e não mede taxa de falsos positivos em campo aberto.

## Reprodução

```powershell
$env:KERAS_HOME="$env:TEMP\keras_check"; $env:MPLCONFIGDIR="$env:TEMP\mpl_check"
.\.venv\Scripts\python.exe -B runs\trackb_a0_psf_shift_aug_v1\run_frente3a.py
```

Confirmar `validated_frente3a_interventions` em [run_frente3a.txt](run_frente3a.txt), [inputs.sha256](inputs.sha256) e integridade em [outputs.sha256](outputs.sha256).
