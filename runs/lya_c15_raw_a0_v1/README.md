# Frente 1 · Bateria diagnóstica C1.5 e SmoothGrad no modelo linear `A0_raw_gri`

Diário científico de 16/12/2026 (execução da Frente 1 definida em `D021` em [docs/DECISOES.md](../../docs/DECISOES.md)). Avalia a mesma bateria contrafactual de [C1.5.1–3](../lya_c15_controls_v1/README.md) e [C1.5.4–6 + SmoothGrad](../lya_c15_extended_v1/README.md) sobre os checkpoints lineares congelados **`A0_raw_gri`** (`A0_v4` de [twin_paths_v4](../controlled_32x32_gri_griz_twin_paths_v4/RESULT.md) e as 7 sementes pareadas `20260902..20260908` de [raw_seed_robustness_v1](../controlled_32x32_gri_griz_raw_seed_robustness_v1/RESULT.md)), que operam diretamente sobre arrays `[g, r, i]` normalizados por `asinh` ajustada apenas no treino, sem renderização Lupton nem compressão JPEG.

Total executado sem retreinamento nem download externo: `90` passes × `561` fontes × `8` modelos = `403.920` inferências (`50.490` por modelo, como registrado em [run_a0_c15.txt](run_a0_c15.txt)) e `10.098` mapas SmoothGrad no `A0_v4` ([run_a0_saliency.txt](run_a0_saliency.txt)). Os artefatos binários, tabulares e scripts desta pasta permanecem fora do Git (versionando apenas este relatório revisado e as figuras compactas conforme [docs/PUBLICATION_BOUNDARY.md](../../docs/PUBLICATION_BOUNDARY.md)).

## Síntese — Fato, Inferência e Decisão

**Fato.**

1. **Gates de integridade, paridade e auditoria de sobreposição (`4/4` aprovados):**
   - **Gate 1 (paridade interna `A0_v4`):** nas `664` fontes de teste do manifesto pareado (`griz_signed_asinh.npy`), `A0_v4` reproduziu [test_predictions.csv](../controlled_32x32_gri_griz_twin_paths_v4/A0_raw_gri/outputs/test_predictions.csv) com `max_abs_diff = 1,79e-07` e `argmax_match = True`.
   - **Gate 2 (sobreposição COSMOS e cruzamento espacial SC4K em `Array_GIRZ`):** a extração dos IDs COSMOS nos caminhos `Array_GIRZ` do `A0` identificou `10` objetos coincidentes com a coorte C1.5 de `561` fontes (`8` pares afetados nos `261` primários, restando `253` pares `unseen_primary`, registrados em [cohort_a0_audit.csv](cohort_a0_audit.csv)). Adicionalmente, o cruzamento por coordenadas esféricas (`SkyCoord.match_to_catalog_sky`) das `3.316` entradas `SC4K` (`crossmatch`) de `Array_GIRZ` contra todas as `561` fontes da coorte C1.5 (`cosmos_id` exato = `0`) encontrou **nenhuma coincidência em `<= 1,0″`** (separação mínima global = `1,4617″`), apenas `3` entradas em `<= 2,0″` (`2` pares primários), `11` em `<= 4,8″` (`10` doadores primários: `9` de `train`, `2` de `test`), `19` em `<= 7,2″` e `32` em `<= 10,0″` ([sc4k_coordinate_crossmatch.csv](sc4k_coordinate_crossmatch.csv), [sc4k_crossmatch_summary.json](sc4k_crossmatch_summary.json)).
   - **Gates 3 e 4:** todas as fontes `zero=True` mantiveram diferença `0,0` entre `off` e as intervenções determinísticas; os hashes SHA-256 dos pesos dos 8 modelos permaneceram idênticos antes e depois das execuções (`gate3_zero_invariance=pass`, `gate4_all_8_weights_immutable=pass`).
2. **Contraste cromático e dependência de `r+` persistem sem Lupton/JPEG (`7/7` sementes unânimes nos contrastes principais, `n = 261`):**
   - Em `A0_7seed_mean`, `g+` central supera `off` (`+17,95` a `+20,58 pp`), `flat` (`+13,46` a `+15,22 pp`), `flat3` (`+5,31` a `+6,29 pp`) e `i+` (`+21,57` a `+25,62 pp`), próximo do Lupton RGB (`+19,54` a `+25,29 pp` em `g − off`; `+15,71` a `+20,31 pp` em `g − flat`). No `A0_v4` isolado, os ganhos são ligeiramente maiores (`g − off` entre `+22,61` e `+28,35 pp`).
   - A assimetria `ref` vs `A` em `r+` reproduz-se integralmente nos arrays lineares: em `ref HETDEX`, `g − r` é **`+4,60 ± 3,02 pp`** na média de 7 sementes (`+10,73 pp` no `A0_v4`) contra **`+5,36 pp`** no Lupton RGB; em `A HETDEX`, sobe para **`+19,16 ± 4,35 pp`** (`+29,89 pp` no `A0_v4`) contra **`+21,46 pp`** no Lupton RGB. Nos controles, passa de `+17,02 ± 4,45 pp` (`ref`) para `+22,55 ± 3,37 pp` (`A`).
3. **Curva de raio (`r_s = 0,00″ → 1,50″`), centralização (`d8`) e controles de ruído persistem (`7/7` sementes):**
   - Sob fluxo igualado no recorte (`equal`), a taxa positiva cai monotonicamente com $r_s$ em todos os modelos `A0`: `g − rs150_eq` = `+11,88 ± 1,43 pp` (`ref HETDEX`), `+12,26 ± 2,16 pp` (`A HETDEX`), `+10,51 ± 1,71 pp` (`ref control`) e `+11,00 ± 0,82 pp` (`A control`) nas 7 sementes (7/7 positivas), comparável a `+9,58` a `+13,41 pp` no Lupton RGB.
   - Em `d8` (`1,20″`, média das 4 direções), a queda `g − d8` na média de 7 sementes (`+9,36` a `+11,11 pp`; `+13,70` a `+20,21 pp` no `A0_v4`) é igual ou ligeiramente superior à do Lupton RGB (`+6,99` a `+10,25 pp`).
   - Os controles de ruído de média zero (`sky_white_g`, `rms_psf_g`, `rms_psf_gri`) permanecem próximos de `off` (`delta_off` entre `-1,32 pp` e `+1,55 pp` na média de 7 sementes; `-0,46 pp` a `+2,99 pp` no `A0_v4`), enquanto `sky_on_g` preserva ou eleva ligeiramente `g+` (`+1,28` a `+1,88 pp` acima de `g` nas 7 sementes, 7/7 negativas em `g − sky_on_g`).
4. **Sensibilidade à exclusão de sobreposições (`unseen_primary`, `n = 253`, e `unseen_strict_4p8`, `n = 243`):** Todos os contrastes em `unseen_primary` diferem por menos de `0,6 pp` da amostra completa (`n = 261`) na média de 7 sementes (e `< 1,0 pp` em `valid_unseen`, `n = 245` vs `valid`, `n = 250`). Excluindo simultaneamente os `8` pares COSMOS sobrepostos e os `10` pares primários a `<= 4,8″` de vizinhos `SC4K` em `Array_GIRZ` (`unseen_strict_4p8`, `n = 243`), todos os seis contrastes centrais no `A0_v4` variam no máximo **`1,334 pp`** frente a `all_261` e **`1,363 pp`** frente a `unseen_primary_253`, sem alterar direção ou hierarquia. [Comparação direta](a0_vs_lupton_comparison.csv) · [Resumo do cruzamento SC4K](sc4k_crossmatch_summary.json).
5. **SmoothGrad no `A0_v4` (`10.098` mapas + gate de linearização):** O gate de linearização teve `max_abs_softmax_diff = 0,00e+00` ([a0_saliency_validation.txt](a0_saliency_validation.txt)). Em relação ao Lupton RGB, o `A0_v4` apresenta saliência mais distribuída (`mass8` entre `54,4%` e `59,1%` vs `63,7%–72,0%` no Lupton) e centroide basal deslocado (`cx_offset` em `off` de `-0,14` a `-0,28 px`). Ainda assim, `mass8` cresce quando `g+` é injetado (`+0,42` a `+0,82 pp` sobre `off`), decresce monotonicamente de `g` para `rs030_eq → rs060_eq → rs150_eq` (`g − rs150_eq` entre `+0,40` e `+0,54 pp`, `IC95%` > 0 nos 4 grupos), inverte sinal em `ref r+` (`g − r = -0,95 pp` em HETDEX vs `+0,77 pp` em `A HETDEX`), e desloca o centroide para `+x` em `d8_xp` (`g − d8_xp` em `cx_offset` de `-0,123` a `-0,190 px`, `IC95%` excluindo zero nos 4 grupos). [Resumo SmoothGrad](a0_saliency_summary.csv) · [Contrastes SmoothGrad](a0_saliency_contrasts.csv).

**Inferência.**
- **O padrão C1.5 não é um subproduto da renderização Lupton ou da compressão JPEG:** ao remover completamente `make_lupton_rgb` e JPEG — usando arrays lineares `[g, r, i]` com `asinh` global fixa — a CNN `A0_raw_gri` mantém praticamente inalterados o domínio cromático de `g+`, a dependência `ref` vs `A` em `r+`, a queda monotônica com raio intrínseco $r_s$ sob fluxo igualado, a penalização por descentramento (`d8`) e a imunidade a ruído gaussiano de média zero.
- A dependência de `r+` entre `ref` e `A` decorre, portanto, da **estrutura de PSF/resolução das imagens de entrada combinada ao viés indutivo desta arquitetura CNN**, e não de saturação ou quantização de cor do Lupton/JPEG.
- As diferenças nos níveis absolutos de `mass8` e na amplitude de deslocamento `cx_offset` do SmoothGrad entre Lupton (`[0, 1]`) e `A0_v4` (`asinh`) são coerentes com diferença de arquitetura/treinamento e com a aplicação do mesmo `smooth_noise = 0,20` em espaços de escala distintos (`[0, 1]` vs `asinh`).

**Decisão.**
- Concluir a **Frente 1** com evidência consistente em `8` modelos `A0_raw_gri` (`v4` + 7 sementes) e `10.098` mapas SmoothGrad: substituir Lupton/JPEG por arrays lineares `[g, r, i]` (mantendo a mesma arquitetura CNN e divisão de dados) **não elimina** os vieses de compacticidade, centralização e sensibilidade à PSF/`r+`.
- Manter artefatos binários, tabulares e scripts de `runs/lya_c15_raw_a0_v1/` fora do Git (publicando apenas este relatório e as figuras compactas), registrar como `D022` em `docs/DECISOES.md` e priorizar os próximos passos na **Frente 2 (piloto fotométrico calibrado `NB711`/`NB816` após gates G3–G6)** ou em **Frente 3 (novo contrato de treino/representação invariante à PSF/escala)**.

## Comparação direta: Lupton RGB congelado vs. `A0_raw_gri` (`n = 261` pares primários, diferenças em pp)

| Métrica | `ref · HETDEX` Lupton \| `A0_v4` \| `A0 7-seed` | `A · HETDEX` Lupton \| `A0_v4` \| `A0 7-seed` | `ref · control` Lupton \| `A0_v4` \| `A0 7-seed` | `A · control` Lupton \| `A0_v4` \| `A0 7-seed` |
|---|---|---|---|---|
| `rate_off` (%) | `58,62` \| `56,32` \| `64,75 ± 2,43` | `63,22` \| `54,79` \| `67,93 ± 4,10` | `63,60` \| `56,70` \| `67,54 ± 5,65` | `75,48` \| `63,22` \| `75,48 ± 3,55` |
| `rate_g` (%) | `80,46` \| `78,93` \| `82,70 ± 3,20` | `85,44` \| `83,14` \| `86,43 ± 1,56` | `88,89` \| `83,52` \| `88,12 ± 2,05` | `95,02` \| `89,66` \| `93,71 ± 1,95` |
| `g − off` | `+21,84` \| `+22,61` \| `+17,95 ± 1,32` | `+22,22` \| `+28,35` \| `+18,50 ± 3,19` | `+25,29` \| `+26,82` \| `+20,58 ± 3,95` | `+19,54` \| `+26,44` \| `+18,23 ± 1,77` |
| **`g − r`** | **`+5,36` \| `+10,73` \| `+4,60 ± 3,02`** | **`+21,46` \| `+29,89` \| `+19,16 ± 4,35`** | `+18,77` \| `+20,31` \| `+17,02 ± 4,45` | `+26,44` \| `+31,80` \| `+22,55 ± 3,37` |
| `g − i` | `+25,29` \| `+26,82` \| `+21,57 ± 1,96` | `+25,67` \| `+32,95` \| `+25,18 ± 3,59` | `+24,90` \| `+29,89` \| `+25,62 ± 4,41` | `+22,22` \| `+29,50` \| `+25,62 ± 2,57` |
| `g − flat` | `+16,86` \| `+17,62` \| `+14,23 ± 2,02` | `+18,01` \| `+24,90` \| `+15,22 ± 2,80` | `+20,31` \| `+21,46` \| `+14,45 ± 2,62` | `+15,71` \| `+19,54` \| `+13,46 ± 1,14` |
| `g − flat3` | `+8,05` \| `+9,96` \| `+5,91 ± 1,23` | `+9,96` \| `+15,33` \| `+6,29 ± 2,14` | `+8,81` \| `+10,73` \| `+5,31 ± 1,66` | `+7,28` \| `+10,73` \| `+5,97 ± 0,58` |
| `g − d8` (`1,20″`) | `+6,99` \| `+13,70` \| `+10,40 ± 1,18` | `+10,25` \| `+20,21` \| `+11,11 ± 2,23` | `+9,87` \| `+14,18` \| `+9,36 ± 1,65` | `+8,24` \| `+13,98` \| `+10,47 ± 1,11` |
| `g − rs060_eq` | `+5,75` \| `+11,88` \| `+7,72 ± 1,73` | `+7,28` \| `+15,71` \| `+7,72 ± 1,72` | `+5,36` \| `+8,05` \| `+5,64 ± 1,03` | `+5,75` \| `+8,05` \| `+6,40 ± 0,69` |
| `g − rs150_eq` | `+9,96` \| `+14,94` \| `+11,88 ± 1,43` | `+13,41` \| `+22,61` \| `+12,26 ± 2,16` | `+9,58` \| `+15,33` \| `+10,51 ± 1,71` | `+9,58` \| `+15,71` \| `+11,00 ± 0,82` |
| `g − rs150_tot` | `+15,71` \| `+18,01` \| `+14,78 ± 1,73` | `+17,24` \| `+25,29` \| `+15,65 ± 2,48` | `+16,86` \| `+22,22` \| `+15,33 ± 2,60` | `+16,09` \| `+19,92` \| `+14,34 ± 1,03` |
| `sky_white_g − off` | `+0,00` \| `+1,15` \| `+1,37 ± 0,49` | `−0,54` \| `+0,54` \| `+1,08 ± 0,45` | `+1,00` \| `+1,38` \| `+1,26 ± 1,08` | `−1,92` \| `+2,99` \| `+1,55 ± 0,84` |
| `rms_psf_g − off` | `+1,38` \| `−0,46` \| `+0,68 ± 1,01` | `−0,08` \| `−0,38` \| `−0,53 ± 0,79` | `+1,61` \| `−0,46` \| `−0,90 ± 1,41` | `−0,92` \| `+0,23` \| `−1,32 ± 0,96` |
| `rms_psf_gri − off` | `+1,69` \| `+1,15` \| `+0,61 ± 0,66` | `−0,54` \| `−0,08` \| `−0,57 ± 0,70` | `+2,30` \| `+1,38` \| `−0,13 ± 1,33` | `−1,15` \| `+1,61` \| `−1,00 ± 0,75` |
| `g − sky_on_g` | `−2,68` \| `−1,53` \| `−1,71 ± 0,69` | `−1,61` \| `−0,54` \| `−1,88 ± 0,95` | `−1,00` \| `−1,76` \| `−1,28 ± 0,61` | `−0,61` \| `−1,30` \| `−1,35 ± 0,72` |

- Todos os contrastes `g − {off, r, i, flat, flat3, d8, rs060_eq, rs150_eq, rs150_tot}` têm direção positiva em **7/7** sementes (`neg_cnt = 0`), e `g − sky_on_g` é negativa em **7/7** sementes. Fonte: [a0_vs_lupton_comparison.csv](a0_vs_lupton_comparison.csv), [a0_summary.csv](a0_summary.csv) e [a0_contrasts.csv](a0_contrasts.csv).

## Saliência SmoothGrad (`A0_v4`, `10.098` mapas, `n = 261`)

| Variante · Amostra | `off` (`mass8`) | `g` | `r` | `flat` | `rs030_eq` | `rs060_eq` | `rs150_eq` | `rms_psf_g` | `d8_xp` (`mass_shift4` `g→d8_xp`) | `g − d8_xp` em `cx_offset` `[IC95%]` |
|---|---|---|---|---|---|---|---|---|---|---|
| `ref · HETDEX` | `57,73%` | `58,15%` | `59,09%` | `57,89%` | `57,89%` | `57,77%` | `57,74%` | `57,41%` | `57,23%` (`7,81% → 8,68%`) | `−0,161 px` `[−0,194, −0,128]` |
| `A · HETDEX` | `55,49%` | `56,12%` | `55,35%` | `55,56%` | `55,84%` | `55,72%` | `55,69%` | `55,13%` | `55,21%` (`7,05% → 8,01%`) | `−0,123 px` `[−0,160, −0,086]` |
| `ref · control` | `56,61%` | `57,43%` | `57,81%` | `56,92%` | `57,21%` | `57,03%` | `56,90%` | `56,47%` | `56,35%` (`7,90% → 8,83%`) | `−0,190 px` `[−0,227, −0,155]` |
| `A · control` | `54,90%` | `55,60%` | `54,41%` | `55,14%` | `55,35%` | `55,19%` | `55,13%` | `54,68%` | `54,67%` (`7,00% → 8,03%`) | `−0,148 px` `[−0,185, −0,112]` |

- Em `unseen_primary` (`n = 253`), `g − d8_xp` em `cx_offset` mantém o mesmo sinal e significância (`−0,121` a `−0,190 px`). Fonte: [a0_saliency_summary.csv](a0_saliency_summary.csv) e [a0_saliency_contrasts.csv](a0_saliency_contrasts.csv).

## Figuras inspecionadas

- **Comparação de respostas C1.5 (Lupton RGB vs. `A0_raw_gri`):** ![Comparação A0](a0_c15_comparison.png)
- **Saliência SmoothGrad (`A0_v4` vs. Lupton RGB):** ![Saliência A0](a0_saliency.png)

## Limitações

- Como documentado em `hetdex_hpsc2_gri32_zp_alignment_audit_v1` e verificado em [cohort_a0_audit.csv](cohort_a0_audit.csv), os arrays históricos `Array_GIRZ` usados para treinar `A0_raw_gri` coincidem por ID COSMOS com `10` entradas da coorte C1.5 (`8` pares primários, `2` no split de teste e `6` no split de treino de `A0`), além de `10` doadores primários com vizinho `SC4K` em `<= 4,8″` (`0` em `<= 1,0″`, separação mínima `1,4617″`). As análises de sensibilidade `unseen_primary` (`n = 253`) e `unseen_strict_4p8` (`n = 243`) preservam todos os efeitos (`max |Δ| <= 1,363 pp` no `A0_v4`).
- `A0_raw_gri` usa normalização global `asinh` ajustada no conjunto pareado COSMOS/SC4K (`n = 4.774` de treino), sem reajuste no subconjunto HETDEX, e o protocolo SmoothGrad usa `smooth_noise = 0,20` diretamente nesse tensor normalizado.
- As mesmas limitações astrofísicas de `D021` aplicam-se: controles pareados não medem falsos positivos populacionais e os testes com ruído modelam ruído gaussiano estacionário aditivo, não ruído de Poisson dependente da fonte.

## Reprodução

No ambiente `.venv` validado (`Python 3.12.10`, `tensorflow 2.21.0`, `astropy 8.0.1`, `matplotlib 3.11.2`, `tf-keras-vis 0.8.7`), a partir da raiz do repositório:

```powershell
$env:KERAS_HOME="$env:TEMP\keras_check"; $env:MPLCONFIGDIR="$env:TEMP\mpl_check"
.\.venv\Scripts\python.exe -B runs\lya_c15_raw_a0_v1\run_a0_c15.py
.\.venv\Scripts\python.exe -B runs\lya_c15_raw_a0_v1\run_a0_saliency.py
.\.venv\Scripts\python.exe -B runs\lya_c15_raw_a0_v1\run_sc4k_crossmatch.py
```

Confirmar `validated_a0_c15` em [run_a0_c15.txt](run_a0_c15.txt), `validated_a0_saliency` em [run_a0_saliency.txt](run_a0_saliency.txt), `validated_sc4k_crossmatch` em [run_sc4k_crossmatch.txt](run_sc4k_crossmatch.txt), [inputs.sha256](inputs.sha256) e integridade em [outputs.sha256](outputs.sha256).
