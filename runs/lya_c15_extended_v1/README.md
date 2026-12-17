# C1.5 · Consolidação (C1.5.1–6) e Saliência SmoothGrad no GRI 32×32

Diário científico de 16/12/2026. Extensão controlada do Track B com o checkpoint [controlled_32x32_baseline_v1](../controlled_32x32_baseline_v1/outputs/model.keras) congelado (`SHA-256: 9b445763490fa3c814518de7daa6e5ff9ea87e3b3bcb8eac27ebac0ebdb7fed7`; assinatura dos pesos `3b8c9f4e93b0a04baa8328935599d736bb37868f3848171628d2f7909807e9bb`). Continuação direta de [C1.5.1–3](../lya_c15_controls_v1/README.md). O ciclo completo soma `69.564` classificações (`21.318` em C1.5.1–3 + `14.586` em C1.5.4 + `33.660` em C1.5.6) e `10.098` mapas SmoothGrad (além do gate `refbase0` de `561` mapas contra [C1.4](../lya_c14_line_v1/README.md)). Decisão formal registrada como `D021` em [docs/DECISOES.md](../../docs/DECISOES.md). Nenhum arquivo histórico ou de entrada foi alterado, e os artefatos binários, tabulares e scripts permanecem fora do repositório público Git (versionando apenas este relatório revisado e as figuras compactas conforme [docs/PUBLICATION_BOUNDARY.md](../../docs/PUBLICATION_BOUNDARY.md)).

## Síntese — Fato, Inferência e Decisão

**Fato.**

1. **C1.5.1–3 (banda, contínuo e centragem — `21.318` inferências, 261 pares primários):** Em [C1.5.1–3](../lya_c15_controls_v1/README.md), o sinal central em `g+` supera o contínuo plano de igual soma (`g − flat`: `+16,86 pp` em `ref` / `+18,01 pp` em `A` nos HETDEX; `+20,31 pp` / `+15,71 pp` nos controles) e a injeção repetida nas três bandas (`g − flat3`: `+8,05 pp` / `+9,96 pp` nos HETDEX; `+8,81 pp` / `+7,28 pp` nos controles). Injetar o mesmo fluxo em `i+` não reproduz `g+` (`g − i`: `+25,29 pp` / `+25,67 pp` nos HETDEX; `+24,90 pp` / `+22,22 pp` nos controles). A resposta a `r+` depende fortemente da representação: em `HETDEX`, `g − r` vale `+5,36 pp` (`IC95% [−0,38, 11,11]`) em `ref` contra `+21,46 pp` (`[15,71, 27,20]`) em `A`; nos controles, `+18,77 pp` vs `+26,44 pp`. Deslocar `g+` em `1,20″` (`d8`) reduz a taxa positiva em `6,99 pp` (`ref`) e `10,25 pp` (`A`) nos HETDEX e em `9,87 pp` (`ref`) e `8,24 pp` (`A`) nos controles. [Contrastes C1.5.1–3](../lya_c15_controls_v1/contrasts.csv).
2. **C1.5.4 (curva morfológica de raio $r_s$ — `14.586` inferências, 261 pares primários):** A taxa positiva e o score decrescem monotonicamente conforme $r_s$ aumenta de `0,00″` (pontual) para `1,50″` mesmo com fluxo igualado dentro do recorte `32×32` (`equal`). Sob fluxo igualado no recorte, HETDEX cai de `80,46%` (`210`) para `70,50%` (`184`) em `ref` (`rs000 − rs150_eq = +9,96 pp`, `IC95% [6,51, 13,79]`) e de `85,44%` (`223`) para `72,03%` (`188`) em `A` (`+13,41 pp`, `[9,58, 17,62]`); os controles caem de `88,89%` (`232`) para `79,31%` (`207`) em `ref` e de `95,02%` (`248`) para `85,44%` (`223`) em `A` (ambos `+9,58 pp`, `[6,13, 13,41]`). Sob fluxo total pré-corte fixo (`tot`), a fração mediana capturada dentro do recorte cai de `98,96%` (`0,00″`) para `49,44%` (`1,50″`), ampliando `rs000 − rs150_tot` para `+15,71 pp` (`ref HETDEX`), `+17,24 pp` (`A HETDEX`), `+16,86 pp` (`ref control`) e `+16,09 pp` (`A control`). O padrão persiste no subconjunto `valid` (`n = 250`). [Resumo C1.5.4](c154_summary.csv) · [Contrastes C1.5.4](c154_contrasts.csv) · [Captura](c154_flux_capture.csv).
3. **C1.5.5 (estratificação física — 261 pares primários):** Em `g_minus_off`, a correlação de Spearman bruta com $T_{g+}$ ($\rho = 0,508\text{–}0,620$) acompanha de perto $z_{\mathrm{HETDEX}}$ ($\rho = 0,514\text{–}0,627$). Ao controlar simultaneamente por $z_{\mathrm{HETDEX}}$ e pelo fluxo injetado $g_{\mathrm{nJy}}$, a correlação parcial de $T_{g+}$ desaparece (`partial_rho = -0,018` a `+0,011` em `g_minus_off`, e `-0,040` a `+0,021` nos cinco contrastes testados), pois $\rho(T, z)$ varia de `0,854` a `1,000` nos estratos. Já `sn` ($\rho = -0,189$ a `-0,376`; parcial `-0,096` a `-0,219`) e `flux_lya` ($\rho = -0,225$ a `-0,407`; parcial `-0,121` a `-0,179`) exibem associação negativa com o ganho de score em `g_minus_off`. [Estratos](c155_strata.csv) · [Correlações](c155_correlations.csv).
4. **C1.5.6 (controles de ruído de média zero — `33.660` inferências, 5 sementes, 261 pares primários):** Todas as cinco perturbações de média zero (`sky_white_g`, `sky_white_gri`, `rms_white_g`, `rms_psf_g`, `rms_psf_gri`) permanecem próximas de `off` (`delta_off` entre `-1,92 pp` em `A control sky_white_g` e `+2,30 pp` em `ref control rms_psf_gri`), muito abaixo dos ganhos de `g+` central (`+19,54 pp` a `+25,29 pp`). Adicionar ruído empírico do céu sobre `g+` (`sky_on_g`) mantém ou eleva discretamente os positivos (`+0,61 pp` a `+2,68 pp` acima de `g`). [Resumo C1.5.6](c156_summary.csv) · [Contrastes C1.5.6](c156_contrasts.csv).
5. **SmoothGrad (`tf-keras-vis 0.8.7` — `10.098` mapas + gate `refbase0`):** O gate em `refbase0` contra [C1.4](../lya_c14_line_v1/README.md) obteve paridade exata (`mean_abs_m8 = 0,000000`, `max_abs_m8 = 0,000000`, `stack_pearson_r = 1,000000`). A fração central `mass8` (`r < 8 px`) acompanha monotonicamente a compacticidade sob fluxo igualado (em `A HETDEX`: `71,39%` em `g` → `70,47%` em `0,30″` → `69,46%` em `0,60″` → `68,42%` em `1,50″`, contra `68,00%` em `off` e `67,93%` em `rms_psf_g`; em `ref HETDEX`: `68,66% → 67,66% → 66,58% → 65,60%`, contra `64,82%` em `off` e `64,97%` em `rms_psf_g`). Em `ref HETDEX`, `r+` retém `mass8 = 68,49%` (`g − r = +0,17 pp [−0,52, +0,83]`), espelhando a sensibilidade dependente de representação vista em `C1.5.1`, enquanto em `A HETDEX` a diferença é `+1,70 pp [0,87, 2,56]`. Ao deslocar `g+` por `+8 px` em `+x` (`d8_xp`, `1,20″`), o centroide da saliência desloca-se em `+x` (`g − d8_xp` em `cx_offset` entre `-0,73` e `-0,90 px`, `IC95%` excluindo zero nos quatro grupos) e `mass_shift4` ao redor de `(+8, 0) px` sobe de `5,96%–7,07%` (`g`) para `9,70%–10,80%` (`d8_xp`). [Validação](saliency_validation.txt) · [Resumo Saliência](saliency_summary.csv) · [Contrastes Saliência](saliency_contrasts.csv).

**Inferência.**
- Os seis blocos de perturbação (`C1.5.1–6`) e os `10.098` mapas SmoothGrad convergem para um mecanismo único do classificador Track B congelado: a CNN **não** responde a ruído de média zero nem a artefatos de variância do pipeline Lupton/JPEG (`C1.5.6`), mas responde continuamente ao **contraste cromático central dominado por `g+`** (`C1.5.1–2`) e à **compacticidade espacial dentro de `r < 8 px`** (`C1.5.3–4` e SmoothGrad), com dependência sensível à representação em `r+` entre a resolução nativa (`ref`) e a PSF homogeneizada (`A`).
- A correlação bruta aparente com a transmissão $T_{g+}$ (`C1.5.5`) é **indistinguível de confundimento por redshift e fluxo `g_nJy` projetado** nesta amostra ($\rho(T, z) \in [0,854, 1,000]$ nos estratos): não fornece evidência de reconhecimento espectroscópico independente de Lyα. A correlação negativa com $S/N$ e `flux_lya` reflete menor fluxo/margem basal em redshifts maiores (onde há mais espaço para ganho de score) e efeitos de seleção.

**Decisão.**
- Encerrar o bloco contrafactual **C1.5 (1–6 + SmoothGrad)** sobre o checkpoint Lupton-RGB congelado `controlled_32x32_baseline_v1`, sem novo treino sobre esses mesmos controles e sem reivindicar especificidade espectroscópica à linha Lyα além desses observáveis fotométricos e morfológicos.
- Registrar formalmente a decisão como **`D021`** em [docs/DECISOES.md](../../docs/DECISOES.md) e publicar apenas os relatórios revisados e figuras compactas de `runs/lya_c15_controls_v1/` e `runs/lya_c15_extended_v1/`, mantendo artefatos binários, tabulares e scripts fora do repositório público Git conforme [docs/PUBLICATION_BOUNDARY.md](../../docs/PUBLICATION_BOUNDARY.md).

## Consolidação do ciclo C1.5 (etapas 1–6)

| Hipótese avaliada após C1.4 | Evidência acumulada em C1.5.1–6 + SmoothGrad | Status / Limite material |
|---|---|---|
| H1 · A CNN é enganada por ruído aditivo de média zero ou artefatos de variância Lupton/JPEG | **Refutada (`C1.5.6`):** 5 perturbações de média zero permanecem em `−1,92` a `+2,30 pp` de `off` (`33.660` inferências, 5 sementes). | Limite: ruído estacionário pré-Lupton/JPEG; não modela ruído de Poisson dependente da fonte ou redução de mosaico. |
| H2 · A CNN responde a contraste cromático central dominado por `g+` | **Sustentada (`C1.5.1–2`, SmoothGrad):** `g+` supera `flat` (`+15,71` a `+20,31 pp`), `flat3` (`+7,28` a `+9,96 pp`) e `i+` (`+22,22` a `+25,67 pp`); `r+` depende fortemente da PSF (`g − r`: `+5,36 pp` `ref HETDEX` vs `+21,46 pp` `A HETDEX`). | Sensibilidade de representação acoplada (`ref` vs `A` muda PSF, textura e ruído simultaneamente). |
| H3 · A distribuição espacial (compacticidade e centralização) afeta a decisão mesmo com fluxo igualado no recorte | **Sustentada (`C1.5.3–4`, SmoothGrad):** taxa positiva cai monotonicamente com $r_s \in [0,00″, 1,50″]$ sob fluxo igualado (`rs000 − rs150_eq`: `+9,58` a `+13,41 pp`); `mass8` decresce monotonicamente e `d8_xp` desloca o centroide da saliência em `+0,73` a `+0,90 px` para `+x`. | Mede o comportamento do checkpoint congelado Track B (`32×32` Lupton RGB), não do arquivo histórico ausente `32x32MODEL.h5`. |
| H4 · A CNN reconhece especificamente a curva de transmissão de Lyα de forma independente de `z` e brilho | **Não sustentada (`C1.5.5`):** `partial_rho` de $T_{g+}$ colapsa para `−0,018` a `+0,011` em `g_minus_off` ao controlar por `(z_hetdex, g_nJy)`. | $\rho(T, z) \ge 0,854$ nos estratos impede isolar transmissão física sem variação independente de banda/redshift. |

## Resultados detalhados — C1.5.4 (curva de raio $r_s$, `n = 261` pares primários)

| Variante · Amostra | Captura `0,00″` / `0,60″` / `1,50″` | `off` | `rs000` (`0,00″`) | `rs030_eq` (`0,30″`) | `rs060_eq` (`0,60″`) | `rs100_eq` (`1,00″`) | `rs150_eq` (`1,50″`) | `rs000 − rs150_eq` `[IC95%]` | `rs150_tot` | `rs000 − rs150_tot` `[IC95%]` |
|---|---|---|---|---|---|---|---|---|---|---|
| `ref · HETDEX` | `98,96%` / `87,33%` / `49,44%` | `58,62%` (`153`) | `80,46%` (`210`) | `79,31%` (`207`) | `74,71%` (`195`) | `71,65%` (`187`) | `70,50%` (`184`) | `+9,96 pp` `[6,51, 13,79]` | `64,75%` (`169`) | `+15,71 pp` `[11,48, 20,31]` |
| `A · HETDEX` | `98,96%` / `87,33%` / `49,44%` | `63,22%` (`165`) | `85,44%` (`223`) | `82,76%` (`216`) | `78,16%` (`204`) | `73,56%` (`192`) | `72,03%` (`188`) | `+13,41 pp` `[9,58, 17,62]` | `68,20%` (`178`) | `+17,24 pp` `[12,64, 21,84]` |
| `ref · control` | `98,96%` / `87,33%` / `49,44%` | `63,60%` (`166`) | `88,89%` (`232`) | `85,06%` (`222`) | `83,52%` (`218`) | `80,46%` (`210`) | `79,31%` (`207`) | `+9,58 pp` `[6,13, 13,41]` | `72,03%` (`188`) | `+16,86 pp` `[12,26, 21,46]` |
| `A · control` | `98,96%` / `87,33%` / `49,44%` | `75,48%` (`197`) | `95,02%` (`248`) | `92,72%` (`242`) | `89,27%` (`233`) | `85,44%` (`223`) | `85,44%` (`223`) | `+9,58 pp` `[6,13, 13,41]` | `78,93%` (`206`) | `+16,09 pp` `[11,88, 20,69]` |

- Em `valid` (`n = 250`), a queda em `rs000 − rs150_eq` mantém-se: `+10,40 pp` (`ref HETDEX`), `+13,60 pp` (`A HETDEX`), `+8,40 pp` (`ref control`) e `+8,40 pp` (`A control`). Fonte: [c154_summary.csv](c154_summary.csv) e [c154_contrasts.csv](c154_contrasts.csv).

## Resultados detalhados — C1.5.5 (correlações de Spearman para `g_minus_off`, `n = 261`)

| Variante · Amostra | $\rho(T_{g+})$ `[IC95%]` | $\rho_{\mathrm{parcial}}(T_{g+} \mid g_{\mathrm{nJy}})$ | $\rho_{\mathrm{parcial}}(T_{g+} \mid z, g_{\mathrm{nJy}})$ | $\rho(z_{\mathrm{HETDEX}})$ | $\rho(\mathrm{S/N})$ / parcial `| (z, g_nJy)` | $\rho(\mathrm{flux\_lya})$ / parcial `| (z, g_nJy)` | $\rho(g_{\mathrm{nJy}})$ |
|---|---|---|---|---|---|---|---|
| `ref · HETDEX` | `+0,508` `[0,400, 0,608]` | `+0,414` | `-0,001` | `+0,514` | `-0,189` / `-0,096` | `-0,225` / `-0,126` | `+0,344` |
| `A · HETDEX` | `+0,562` `[0,459, 0,656]` | `+0,483` | `-0,018` | `+0,570` | `-0,256` / `-0,139` | `-0,292` / `-0,154` | `+0,337` |
| `ref · control` | `+0,569` `[0,470, 0,651]` | `+0,499` | `+0,011` | `+0,574` | `-0,270` / `-0,142` | `-0,297` / `-0,121` | `+0,321` |
| `A · control` | `+0,620` `[0,531, 0,694]` | `+0,580` | `-0,008` | `+0,627` | `-0,376` / `-0,219` | `-0,407` / `-0,179` | `+0,273` |

- Em todos os 6 eixos estratificados (`T_bin`, `z_bin`, `sn_bin`, `quality`, `g_nJy_tertile`, `T_within_z`), `rho_T_z` permaneceu entre `0,854` (`z>=2.66_T<0.85`) e `1,000`. Fonte: [c155_correlations.csv](c155_correlations.csv) e [c155_strata.csv](c155_strata.csv).

## Resultados detalhados — C1.5.6 (controles de ruído, média de 5 sementes, `n = 261`, `delta_off` em pp)

| Variante · Amostra | `off` | `sky_white_g` | `sky_white_gri` | `rms_white_g` | `rms_psf_g` | `rms_psf_gri` | `g` | `sky_on_g` |
|---|---|---|---|---|---|---|---|---|
| `ref · HETDEX` | `58,62%` | `58,62%` (`+0,00`) | `59,31%` (`+0,69`) | `58,39%` (`−0,23`) | `60,00%` (`+1,38`) | `60,31%` (`+1,69`) | `80,46%` (`+21,84`) | `83,14%` (`+24,52`) |
| `A · HETDEX` | `63,22%` | `62,68%` (`−0,54`) | `63,83%` (`+0,61`) | `62,30%` (`−0,92`) | `63,14%` (`−0,08`) | `62,68%` (`−0,54`) | `85,44%` (`+22,22`) | `87,05%` (`+23,83`) |
| `ref · control` | `63,60%` | `64,60%` (`+1,00`) | `65,59%` (`+1,99`) | `63,68%` (`+0,08`) | `65,21%` (`+1,61`) | `65,90%` (`+2,30`) | `88,89%` (`+25,29`) | `89,89%` (`+26,28`) |
| `A · control` | `75,48%` | `73,56%` (`−1,92`) | `74,87%` (`−0,61`) | `74,71%` (`−0,77`) | `74,56%` (`−0,92`) | `74,33%` (`−1,15`) | `95,02%` (`+19,54`) | `95,63%` (`+20,15`) |

- Fonte: [c156_summary.csv](c156_summary.csv) e [c156_contrasts.csv](c156_contrasts.csv).

## Resultados detalhados — SmoothGrad (`10.098` mapas, `n = 261`, `mass8` em % e `g − d8_xp` em px)

| Variante · Amostra | `off` | `g` | `r` | `flat` | `rs030_eq` | `rs060_eq` | `rs150_eq` | `rms_psf_g` | `d8_xp` (`mass_shift4` `g→d8_xp`) | `g − d8_xp` em `cx_offset` `[IC95%]` |
|---|---|---|---|---|---|---|---|---|---|---|
| `ref · HETDEX` | `64,82%` | `68,66%` | `68,49%` | `65,28%` | `67,66%` | `66,58%` | `65,60%` | `64,97%` | `63,73%` (`7,07% → 10,80%`) | `−0,742 px` `[−0,810, −0,677]` |
| `A · HETDEX` | `68,00%` | `71,39%` | `69,69%` | `68,62%` | `70,47%` | `69,46%` | `68,42%` | `67,93%` | `66,49%` (`6,06% → 10,16%`) | `−0,895 px` `[−0,981, −0,810]` |
| `ref · control` | `64,92%` | `69,06%` | `67,24%` | `65,59%` | `68,09%` | `67,16%` | `66,16%` | `64,71%` | `64,51%` (`7,00% → 10,58%`) | `−0,732 px` `[−0,798, −0,667]` |
| `A · control` | `69,23%` | `71,97%` | `69,68%` | `70,09%` | `71,12%` | `70,33%` | `69,55%` | `68,68%` | `67,83%` (`5,96% → 9,70%`) | `−0,850 px` `[−0,924, −0,780]` |

- Fonte: [saliency_summary.csv](saliency_summary.csv) e [saliency_contrasts.csv](saliency_contrasts.csv).

## Figuras inspecionadas

- **Curva morfológica de raio (C1.5.4):** ![Curva de raio](c154_radius.png)
- **Estratificação física e confundimento (C1.5.5):** ![Estratificação](c155_stratification.png)
- **Controles de ruído de média zero (C1.5.6):** ![Controles de ruído](c156_noise.png)
- **Saliência SmoothGrad e rastreamento espacial:** ![Saliência](c15_saliency.png)

## Protocolo e validações

1. **C1.5.4 (`run_c154_radius.py`):** perfis exponenciais circulares `exp(-rho * 0,15 / r_s)` em grade `161×161` (`±12″`), convolvidos pela PSF empírica de 74 estrelas (`81×81`, `rho ≤ 24 px`) e pelos kernels de `C1.3` (`ref` e `A`), deslocados subpixel para `(dyg - 0,5, dxg - 0,5)` com `order=1` e recortados em `32×32`. Regimes `equal` (soma no recorte igual a `budget` de `C1.4`) e `tot` (escala total pré-corte `g_nJy`). Validação contra `lya_c15_controls_v1/per_source.csv` (`off` e `rs000` com diferença `< 1e-5`), fontes `zero=True` inalteradas e fingerprint de pesos preservado (`3b8c9f4e93b0a04baa8328935599d736bb37868f3848171628d2f7909807e9bb`).
2. **C1.5.5 (`run_c155_stratify.py`):** cruzamento por `(variant, ID)` entre `lya_c14_line_v1/sources.csv`, `lya_c15_controls_v1/per_source.csv` e `c154_predictions.csv`, com bootstrap pareado de 5.000 reamostragens (semente `20261213`) nos estratos e 2.000 reamostragens nas correlações de Spearman, além de Spearman parcial por ranques controlando por `g_nJy` e `(z_hetdex, g_nJy)`.
3. **C1.5.6 (`run_c156_noise.py`):** $\sigma_{\mathrm{céu}, b}$ estimado por objeto e banda no anel externo `r ≥ 12 px` via `1,4826 * MAD`; ruído branco e convolvido pela PSF efetiva (`eff_psfs`) centrado para média zero (`|média| < 1e-5`) e reescalado ao RMS exato por objeto (`atol=1e-5`) em 5 sementes (`20261213..20261217`), totalizando `33.660` inferências.
4. **SmoothGrad (`run_saliency.py`):** `tf_keras_vis.saliency.Saliency` (`CategoricalScore([1])`, `smooth_samples=20`, `smooth_noise=0,20`, semente `20261213` por condição) sobre clone linearizado do modelo congelado, validado em `refbase0` (`mean_abs_m8 = 0,000000`, `stack_pearson_r = 1,000000`) antes das `9` condições × `2` variantes (`10.098` mapas).

## Limitações

- Todos os testes operam sobre o checkpoint congelado do Track B (`controlled_32x32_baseline_v1`), não sobre o arquivo histórico ausente `32x32MODEL.h5` da tese.
- Os controles de ruído (`C1.5.6`) aplicam ruído gaussiano aditivo estacionário (ou convolvido pela PSF) antes da transformação Lupton e JPEG; não modelam ruído de Poisson dependente da fonte, artefatos de redução de mosaico ou vizinhos físicos.
- O grupo `control` provém de pareamento fotométrico em catálogo e pode conter LAEs não confirmados; suas taxas positivas não estimam falsos positivos populacionais.
- Não há correção para múltiplos testes nos intervalos bootstrap (`95%`) nem propagação das incertezas individuais de fluxo HETDEX, PSF empírica ou astrometria.

## Mapeamento do próximo passo (`pós-D021`)

Encerrado o ciclo C1.5 sobre o checkpoint congelado Lupton-RGB, novas perturbações marginais nesse mesmo modelo tendem a apenas reiterar o mecanismo já caracterizado. Conforme `D021` em [docs/DECISOES.md](../../docs/DECISOES.md), a continuação exige escolher explicitamente entre três frentes:

| Frente | Pergunta científica / técnica | Pré-condições e insumos locais | Limite / gate obrigatório |
|---|---|---|---|
| **1. Recomendado imediato:** Bateria diagnóstica compacta C1.5 no modelo linear `A0_raw_gri` | A sensibilidade a `r+`, escala (`r_s`) e deslocamento (`d8`) observada em C1.5 vem da renderização Lupton/JPEG ou persiste na CNN sobre arrays lineares `[g, r, i]`? | Sem treino nem download externo: reutilizar os cubos FITS `32×32` do C1.4 e o checkpoint `A0_raw_gri` (`D018`) e as 7 sementes `A0` (`D020`) já preservados em `runs/controlled_32x32_gri_griz_twin_paths_v4/` e `runs/controlled_32x32_gri_griz_raw_seed_robustness_v1/`. | Avaliar especificamente a arquitetura/split `A0` sob contratos controlados; não altera a baseline histórica `32×32` RGB nem prova identificação de Lyα. |
| **2. Eixo astrofísico calibrado:** Piloto `NB711` / `NB816` (`D005`) | É possível construir estimativa calibrada local de fluxo de linha e `EW` (com propagação de incerteza) onde há fotometria Subaru estreita direta? | Cumprir os gates `G3–G6` de [docs/NARROWBAND_PHOTOMETRY_CALIBRATION_GATES.md](../../docs/NARROWBAND_PHOTOMETRY_CALIBRATION_GATES.md) (receita exata de contínuo/cor, compatibilidade de abertura/PSF, equações explícitas e validação contra SC4K). | `NB392` e `NB501` continuam bloqueados sem download externo aprovado (colunas ausentes no snapshot local). |
| **3. Eixo de modelagem Track B:** Novo contrato de treino controlado (`Track B`) | Um retreinamento controlado (ex.: regularização de escala/PSF ou entrada linear multipixel/banda) reduz o viés de compacticidade e melhora o compromisso precisão/recall? | Definir previamente manifest congelado, único fator modificado, múltiplas sementes pareadas e comparação completa com `D006` e `D020` antes de qualquer execução. | Não usar `C1.5` como pós-seleção de hiperparâmetros sobre o conjunto de teste sem protocolo pré-declarado. |

No plano de publicação/governança do repositório, decidir à parte quando versionar `docs/DECISOES.md` (`D021`), atualizar manualmente os `Pinned` no perfil do GitHub (`Onirb`) e, se desejado, promover uma síntese pública revisada de C1.5 conforme [docs/PUBLICATION_BOUNDARY.md](../../docs/PUBLICATION_BOUNDARY.md).

## Reprodução

No ambiente `.venv` validado (`Python 3.12.10`, `tensorflow 2.21.0`, `astropy 8.0.1`, `matplotlib 3.11.2`, `tf-keras-vis 0.8.7`), a partir da raiz do repositório:

```powershell
.\.venv\Scripts\python.exe -B runs\lya_c15_extended_v1\run_c154_radius.py
.\.venv\Scripts\python.exe -B runs\lya_c15_extended_v1\run_c155_stratify.py
.\.venv\Scripts\python.exe -B runs\lya_c15_extended_v1\run_c156_noise.py
.\.venv\Scripts\python.exe -B runs\lya_c15_extended_v1\run_saliency.py
```

Confirmar o marcador `validated` em `c154.txt`, `c156.txt`, `validated_saliency` em `saliency.txt`, `validated_c155` em `c155.txt` e integridade dos 28 arquivos em [outputs.sha256](outputs.sha256).
