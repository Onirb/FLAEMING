# Frente 3B · Decomposição cor vs. morfologia no conjunto linear `[g, r, i]` verificado (`6.572` fontes)

Diário científico de 16/12/2026 (execução da Frente 3B após `D022` e `D023` em [docs/DECISOES.md](../../docs/DECISOES.md)). Quantifica quanto do poder discriminativo e dos vieses contrafactuais C1.5 da CNN 2D (`A0_raw_gri`) decorre de fotometria/cor global versus estrutura espacial 2D, usando exclusivamente os recortes lineares `[g+, r+, i+]` verificados por identidade e orientação ([trackb_verified_gri_dataset_v1](../trackb_verified_gri_dataset_v1/metadata.json): `4.727` treino, `1.184` validação, `661` teste interno; `924` HETDEX externo selado). Os checkpoints, arrays, tabelas e scripts permanecem fora do Git (versionando apenas este relatório revisado e a figura compacta conforme [PUBLICATION_BOUNDARY.md](../../docs/PUBLICATION_BOUNDARY.md)).

## Síntese — Fato, Inferência e Decisão

**Fato.**
1. **Base de dados verificada ([metadata.json](../trackb_verified_gri_dataset_v1/metadata.json)):** os `6.572` recortes lineares `32×32` internos e `924` externos passaram pelo parity gate JPEG contra os `30` arquivos sorteados (`seed = 20261216`, `max_mae = 0,0`, `30/30` exatos) e têm normalização `asinh` ajustada apenas no treino (`4.727`). O par espacial `379774` (`train`) / `379556` (`validation`) foi mantido nos splits congelados como em [gri_zp_aligned_b01_hetdex_v1](../gri_zp_aligned_b01_hetdex_v1/README.md).
2. **Hierarquia de representações no teste interno (`n = 661`) e externo HETDEX (`n = 924`, média de 3 sementes `20261216..20261218`):**
   - **Morfologia acromática isolada (`morph_achromatic_MLP`, 8 atributos):** `F1 = 0,5930 ± 0,0060`, `ROC AUC = 0,5690`, `HETDEX = 60,14%` (`LogReg`: `F1 = 0,6000`, `ROC AUC = 0,5695`) — pouco acima do acaso sem informação de cor/fluxo.
   - **Cor isolada (`color_only_MLP`, 3 cores `luptitude` em `r ≤ 10 px`):** `F1 = 0,6944 ± 0,0066`, `ROC AUC = 0,7712`, `HETDEX = 70,71%`.
   - **Fotometria + cor (`phot_color_MLP`, 6 atributos):** **`F1 = 0,7288 ± 0,0017`**, **`ROC AUC = 0,7838`**, `HETDEX = 71,32%` (`LogReg`: `F1 = 0,6915`, `ROC AUC = 0,7233`, `HETDEX = 90,37%`, operando com maior recall e menor precisão `0,6018`).
   - **Fotometria + morfologia (`phot_plus_morph_MLP`, 20 atributos):** `F1 = 0,7382 ± 0,0072`, `ROC AUC = 0,7966`, `HETDEX = 70,13%`.
   - **CNN 2D referência verificada (`cnn_a0_verified`, 3 sementes):** **`F1 = 0,7566 ± 0,0078`**, **`ROC AUC = 0,8299`**, `PR AUC = 0,8248`, **`HETDEX = 78,28% ± 4,57%`** (`z ≥ 3`: `54,75%`).
3. **Controles de destruição espacial sobre `cnn_a0_verified`:**
   - **Média azimutal por anel radial (`cnn_a0_azimuth_avg`, destruindo assimetria 2D e vizinhos não-radiais enquanto preserva cor + perfil radial):** mantém **`F1 = 0,7592 ± 0,0005`**, **`ROC AUC = 0,8208`** (`-0,0091` abaixo da CNN 2D intacta), `HETDEX = 74,42%`.
   - **Permutação aleatória dos pixels por amostra (`cnn_a0_pixel_shuffle`, 5 sorteios):** derruba para `F1 = 0,4853 ± 0,1492`, `ROC AUC = 0,6730`, `HETDEX = 57,28%`.
4. **Decomposição da resposta C1.5 (`n = 261` pares primários `g+`-only em [c15_decomposition_comparison.csv](c15_decomposition_comparison.csv)):**
   - Tanto `phot_color_MLP` quanto `phot_plus_morph_MLP` e `cnn_a0_verified` exibem preferência cromática `g − off` (`+15,6` a `+28,2 pp`), `g − flat` (`+11,1` a `+22,2 pp`), `g − i` (`+19,5` a `+35,2 pp`), queda com abertura estendida (`g − rs150_eq`: `+9,5` a `+16,1 pp` em `phot_color_MLP` porque raio `1,50″` perde fluxo para fora de `r ≤ 10 px`) e queda em `d8` (`+4,9` a `+9,5 pp` em `phot_color_MLP`, `+9,9` a `+16,7 pp` em `phot_plus_morph_MLP`, `+9,7` a `+10,8 pp` em `cnn_a0_verified`).
   - **Diferença diagnóstica crucial em `r+` (`ref` vs `A`):** nos dois modelos tabulares por abertura (`3″`), `g − r` em HETDEX praticamente **não depende** da PSF nativa vs homogeneizada (`phot_color_MLP`: `+22,09 pp` `ref` vs `+18,52 pp` `A`; `phot_plus_morph_MLP`: `+22,61 pp` `ref` vs `+21,97 pp` `A`), enquanto na **`cnn_a0_verified` 2D** ocorre forte inversão/contraste (`+13,54 pp` `ref` vs `+24,52 pp` `A`, salto de `+10,98 pp`).

**Inferência.**
- O poder discriminativo empiricamente útil deste conjunto SC4K/COSMOS provém majoritariamente de **cor fotométrica + fluxo em banda larga (`86,0%` do ganho de `ROC AUC` acima de `0,50` já capturado por 6 variáveis `phot_color_MLP`: `(0,7838 - 0,50) / (0,8299 - 0,50)`)** somados ao **perfil radial simétrico (`cnn_a0_azimuth_avg` preserva `97,2%` do ganho de `ROC AUC`)**.
- Assimetria 2D não-axissimétrica contribui quase nada no teste interno (`ΔROC AUC = +0,0091`, `ΔF1 = -0,0026`), enquanto o acoplamento espúrio entre `r+` e `ref` vs `A` observado desde C1.5 é específico da leitura espacial pixel a pixel da arquitetura CNN quando treinada apenas sobre imagens `COSMOS/SC4K` sem invariância a PSF ou deslocamento.

**Decisão.**
- Fixar **`cnn_a0_verified`** (3 sementes `20261216..20261218`) como referência linear verificada para a **Frente 3A** (`runs/trackb_a0_psf_shift_aug_v1/`).
- Direcionar a Frente 3A especificamente para testar intervenções de contrato de treino em nível de perfil 2D/PSF/deslocamento/escala para verificar se mitigam a assimetria `ref` vs `A` em `r+` e os vieses de `d8`/`r_s` sem perder separação interna (`F1`/`ROC AUC`) nem recuperação externa HETDEX (`924`).
- Registrar como `D024` em [docs/DECISOES.md](../../docs/DECISOES.md).

## Comparação completa de modelos (`n = 661` teste interno; `n = 924` HETDEX)

| Modelo | Família | Attr. | Sementes | Test Acc | Test Prec | Test Rec | Test F1 | ROC AUC | PR AUC | HETDEX 924 | HETDEX z≥3 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `morph_achromatic_MLP` | `tabular_mlp` | 8 | 3 | `0,5633` | `0,5559` | `0,6354` | `0,5930` | `0,5690` | `0,5506` | `60,14%` | `54,97%` |
| `morph_achromatic_LogReg` | `tabular_logreg` | 8 | 1 | `0,5461` | `0,5370` | `0,6798` | `0,6000` | `0,5695` | `0,5612` | `65,91%` | `64,90%` |
| `color_only_LogReg` | `tabular_logreg` | 3 | 1 | `0,6384` | `0,6041` | `0,8066` | `0,6908` | `0,7224` | `0,7198` | `88,64%` | `77,48%` |
| `color_only_MLP` | `tabular_mlp` | 3 | 3 | `0,7005` | `0,7098` | `0,6798` | `0,6944` | `0,7712` | `0,7582` | `70,71%` | `37,53%` |
| `phot_color_LogReg` | `tabular_logreg` | 6 | 1 | `0,6369` | `0,6018` | `0,8127` | `0,6915` | `0,7233` | `0,7257` | `90,37%` | `80,79%` |
| `phot_color_MLP` | `tabular_mlp` | 6 | 3 | `0,7302` | `0,7337` | `0,7241` | `0,7288` | `0,7838` | `0,7752` | `71,32%` | `39,29%` |
| `phot_plus_morph_LogReg` | `tabular_logreg` | 20 | 1 | `0,6157` | `0,5951` | `0,7281` | `0,6549` | `0,6729` | `0,6737` | `81,71%` | `73,51%` |
| `phot_plus_morph_MLP` | `tabular_mlp` | 20 | 3 | `0,7408` | `0,7467` | `0,7301` | `0,7382` | `0,7966` | `0,7861` | `70,13%` | `41,94%` |
| **`cnn_a0_verified`** | `cnn_2d` | 3072 | 3 | `0,7423` | `0,7184` | `0,7996` | **`0,7566`** | **`0,8299`** | `0,8248` | **`78,28%`** | `54,75%` |
| `cnn_a0_azimuth_avg` | `cnn_spatial_ctrl` | 3072 | 3 | `0,7559` | `0,7504` | `0,7684` | `0,7592` | `0,8208` | `0,8160` | `74,42%` | `48,12%` |
| `cnn_a0_pixel_shuffle` | `cnn_spatial_ctrl` | 3072 | 3 | `0,6036` | `0,6802` | `0,3978` | `0,4853` | `0,6730` | `0,6417` | `57,28%` | `40,84%` |

## Figura inspecionada

![Decomposição Cor vs Morfologia](color_vs_morphology_decomposition.png)

## Limitações

- As `20` variáveis tabulares são extraídas diretamente dos mesmos recortes `32×32` lineares em abertura fixa (`r ≤ 10 px` ≈ `3″`) para evitar qualquer vazamento do catálogo fotométrico externo; modelos tabulares não têm acesso a estrutura fora desse raio nem à função de resposta de PSF pixel a pixel.
- O conjunto HETDEX (`924` fontes) contém apenas positivos espectroscópicos (`LAEs`) e mede apenas recall externo, não taxa de falsos positivos populacional.

## Reprodução

```powershell
$env:KERAS_HOME="$env:TEMP\keras_check"; $env:MPLCONFIGDIR="$env:TEMP\mpl_check"
.\.venv\Scripts\python.exe -B runs\trackb_verified_gri_dataset_v1\extract_verified_gri.py
.\.venv\Scripts\python.exe -B runs\trackb_color_vs_morphology_v1\run_decomposition.py
```

Confirmar `validated_verified_gri_extract`, `validated_frente3b_decomposition` em [run_decomposition.txt](run_decomposition.txt), [inputs.sha256](inputs.sha256) e integridade em [outputs.sha256](outputs.sha256).
