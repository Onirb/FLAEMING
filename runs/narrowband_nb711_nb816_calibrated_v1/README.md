# Frente 2 · Piloto fotométrico calibrado em `NB711` e `NB816` (Gates G1–G6)

Diário científico de 16/12/2026 (execução da Frente 2 definida em `D005` e `D021` em [docs/DECISOES.md](../../docs/DECISOES.md), sob os requisitos de [NARROWBAND_PHOTOMETRY_CALIBRATION_GATES.md](../../docs/NARROWBAND_PHOTOMETRY_CALIBRATION_GATES.md)). Separa explicitamente os proxies anteriores (`narrowband_excess_proxy_v1` e `narrowband_excess_response_v2`) de um fluxo de linha e largura equivalente calibrados com propagação analítica e Monte Carlo de incertezas, testado contra todas as `157` fontes conhecidas do SC4K nestes dois filtros (`NB711`: `48`; `NB816`: `109`). `NB392` e `NB501` permanecem **bloqueados** localmente pela ausência de colunas fotométricas e curvas de transmissão INT/WFC no snapshot.

## Scorecard dos Gates G1–G6 (`NB711` e `NB816`)

| Gate | Requisito | `NB711` (`n = 48` SC4K, `z_nom = 4,847`) | `NB816` (`n = 109` SC4K, `z_nom = 5,711`) |
|---|---|---|---|
| **G1** | Curva de transmissão com proveniência | **APROVADO** localmente (`Subaru_Suprime.NB711.dat`: `λ_eff = 7119,88 Å`, `W_eff = 78,40 Å`, `FWHM = 72,34 Å`); `Subaru_Suprime.i.dat` ausente no snapshot, suprido por constante documentada `Δ_BB(i+) = 1389,0 Å` sinalizada nas flags | **APROVADO** localmente (`Subaru_Suprime.NB816.dat`: `λ_eff = 8149,39 Å`, `W_eff = 120,34 Å`, `FWHM = 119,64 Å`); mesma sinalização para `Δ_BB(i+) = 1389,0 Å` |
| **G2** | Magnitude NB e incerteza diretas | **APROVADO** (`SC_NB711_MAG_APER2/3` + `MAGERR`, `48/48` válidas) | **APROVADO** (`SC_NB816_MAG_APER2/3` + `MAGERR`, `109/109` válidas) |
| **G3** | Receita de contínuo e locus empírico | **APROVADO CONDICIONALMENTE** (`SC_ip_MAG_APER2` rastreia `BBmag` com `MAD = 0,100 mag`, `r = 0,970`, inclinação nula em `r+−i+` `p = 0,879`; locus em `n = 91` galáxias de campo: `m = -0,1633`, `b = -0,0208`) | **QUALIFICADO** (locus em `n = 111` galáxias de campo: `m = +0,4094`, `b = -0,0913`; porém resíduo `sc4k_mb − NB816_APER2` correlaciona fortemente com `i+ − z+`, `r = 0,589`, `p = 2,2e-10`) |
| **G4** | Compatibilidade de abertura/PSF | **QUALIFICADO** (`SC_NB711_MAG_APER2 − MBmag` = `+0,319 mag`, `MAD = 0,121`, `r = 0,950`; melhor que `APER3` `MAD = 0,182`) | **FALHA / LIMITADO** (`SC_NB816_MAG_APER2 − MBmag` = `+0,240 mag`, `MAD = 0,425`, `r = 0,523`; `APER3` `MAD = 0,557`, `r = 0,416`) |
| **G5** | Equações explícitas e propagação de erro | **APROVADO** (Bunker 1995 / Sobral+2018; consistência na Tabela A1 tem `MAD = 2,50e-6 dex`, `ρ_F = 0,994`, viés `+0,1204 dex` por uso de `W_eff = 78,40 Å` vs largura efetiva `~58 Å` implícita na Tabela A1) | **APROVADO** (consistência na Tabela A1: `med Δlog10 F = -0,0189 dex`, `MAD = 1,54e-6 dex`, `ρ_F = 1,000`, `ρ_EW0 = 0,994`) |
| **G6** | Validação contra fontes SC4K conhecidas | **APROVADO CONDICIONALMENTE** (`local_aper2_color_corr`: `48/48` fluxos positivos, `100% SNR ≥ 3`, `ρ_F = 0,742`, `ρ_EW0 = 0,860`, `MAD_EW0 = 0,140 dex`) | **FALHA / LIMITADO** (`local_aper2_color_corr`: melhora sobre `raw` de `MAD_F 0,226 → 0,165 dex` e `ρ_F 0,560 → 0,636`, mas retém `MAD_EW0 = 0,301 dex` e apenas `65,1% SNR ≥ 3`) |

## Síntese — Fato, Inferência e Decisão

**Fato.**
1. **Auditoria de catálogo e curvas ([audit_summary.json](audit_summary.json)):** o recorte local `COSMOS2020.csv` (`191.847` linhas, `295` colunas) não contém nenhuma das `157` fontes SC4K `NB711`/`NB816` (`matched_c20_csv_rows = 0`), que estão preservadas integralmente em `SC4K_COSMOS2020.pkl` (`157/157`, `318` colunas). Das `191.847` linhas de `COSMOS2020.csv`, `113.473` têm fotometria `APER3` válida simultânea em `NB711`, `NB816`, `r+`, `i+` e `z+`, de onde extraiu-se amostra determinística de campo (`cosmos_field_locus_sample.csv`, `n = 10.000`, `seed = 20261216`).
2. **Métricas de validação G6 ([calibration_validation_metrics.csv](calibration_validation_metrics.csv)):**
   - Em `NB711` (`n = 48`), `local_aper2_raw` obtém `med Δlog10 F = -0,0352 dex` (`MAD = 0,0755`, `ρ_F = 0,697`, `ρ_EW0 = 0,877`, `85,4% EW0 ≥ 25 Å`); `local_aper2_color_corr` eleva `ρ_F` para `0,742` (`48/48` positivos, `91,7% EW0 ≥ 25 Å`), com deslocamento sistemático de `+0,1208 dex` explicado pela combinação entre `W_eff = 78,40 Å` vs `~58 Å` na Tabela A1 e deslocamento do locus de campo (`b_only = -0,055 mag`).
   - Em `NB816` (`n = 109`), a correção de cor empírica `APER2` reduz `MAD Δlog10 F` de `0,2264` (`raw`) para `0,1648 dex` (`color_corr`), eleva `ρ_F` de `0,560` para `0,636` e `ρ_EW0` de `0,670` para `0,719` (`n+ = 108/109`, `EW0` válido em `95/109`), porém a dispersão remanescente (`MAD_EW0 = 0,3006 dex`, `65,1% SNR ≥ 3`) decorre da baixa concordância fotométrica entre `SC_NB816_MAG_APER2` no COSMOS2020 CLASSIC e `MBmag` nativo da Tabela A1 (`MAD = 0,425 mag`, `r = 0,523`).
   - Propagação Monte Carlo (`2.000` sorteios por fonte) concorda com os erros analíticos: razão mediana `σ_MC / σ_analítico` de `1,02–1,05` em `line_flux` e `1,17–1,51` em `observed_ew` (cauda não-linear próxima ao denominador `f_bb - (Δ_NB/Δ_BB) f_nb -> 0`).
3. **Candidatos CNN `p ≥ 0,9` ([candidates_nb711_nb816_adapter_output.csv](candidates_nb711_nb816_adapter_output.csv)):** na seleção de [narrowband_excess_response_v2](../narrowband_excess_response_v2/report.json), apenas **1** candidato (`ID = 1391108`, `CNN p = 0,9629`, `lp_zBEST = 4,8558`) aponta para `NB711` (`selection_filter_stable_l68_to_u68 = False`) e **0** apontam para `NB816`. Aplicando o adaptador `NB711 APER2`, obtém-se `F_line = (4,72 ± 5,13) × 10^-18 erg s^-1 cm^-2` (`SNR = 0,92 < 3`) e `EW_obs = 31,3 ± 35,6 Å` (sinalizado com `photoz_unstable_l68_u68` e `low_flux_snr_lt_3`).

**Inferência.**
- O contrato dos gates `G1–G6` é operacionalmente viável localmente apenas como **piloto qualificado para `NB711`** (desde que sinalizados o offset `APER2` de `+0,319 mag` vs Tabela A1 e a largura externa `Δ_BB(i+) = 1389,0 Å`). Para **`NB816`**, a discrepância fotométrica entre o COSMOS2020 CLASSIC e o catálogo nativo SC4K impede uso como medida física calibrada sem re-extração/fotometria pareada em imagem original.
- Além disso, candidatos selecionados pela CNN `g+r+i+` (`p ≥ 0,9`) quase nunca habitam as janelas de redshift `NB711` (`1` objeto, não-significativo) ou `NB816` (`0` objetos), concentrando-se em `z ~ 2,2–3,8` (`IA427–IA574`).

**Decisão.**
- Encerrar a **Frente 2** como piloto auditado com adaptador de 13 colunas preservado em [sc4k_nb711_nb816_adapter_output.csv](sc4k_nb711_nb816_adapter_output.csv) e [candidates_nb711_nb816_adapter_output.csv](candidates_nb711_nb816_adapter_output.csv), manter `NB816` sinalizado como bloqueado/limitado nos gates `G4` e `G6`, manter `NB392`/`NB501` bloqueados, e registrar como `D023` em [docs/DECISOES.md](../../docs/DECISOES.md). Não baixar dados externos nesta etapa.

## Tabela de validação G6 (`W_eff`, comparação direta contra Tabela A1 SC4K)

| Banda | Trilha | `n+ / n` | `med Δlog10 F` (dex) | `MAD Δlog10 F` (dex) | `ρ_F` | `med Δlog10 EW0` (dex) | `MAD Δlog10 EW0` (dex) | `ρ_EW0` | `% SNR ≥ 3` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `NB711` | `table_a1_self_consistency` | `48 / 48` | `+0,1204` | `2,5e-6` | `0,994` | `+0,0543` | `0,0128` | `0,958` | `100,0%` |
| `NB711` | `local_aper2_raw` | `48 / 48` | `-0,0352` | `0,0755` | `0,697` | `-0,0857` | `0,0925` | `0,877` | `100,0%` |
| `NB711` | **`local_aper2_color_corr`** | `48 / 48` | `+0,1208` | `0,0932` | `0,742` | `+0,1293` | `0,1405` | `0,860` | `100,0%` |
| `NB711` | `local_aper3_color_corr` | `48 / 48` | `+0,1238` | `0,1369` | `0,792` | `-0,0124` | `0,1759` | `0,797` | `68,8%` |
| `NB816` | `table_a1_self_consistency` | `109 / 109` | `-0,0189` | `1,5e-6` | `1,000` | `-0,0089` | `0,0085` | `0,994` | `98,2%` |
| `NB816` | `local_aper2_raw` | `105 / 109` | `-0,1058` | `0,2264` | `0,560` | `-0,0533` | `0,4946` | `0,670` | `62,4%` |
| `NB816` | **`local_aper2_color_corr`** | `108 / 109` | `-0,0929` | `0,1648` | `0,636` | `-0,1107` | `0,3006` | `0,719` | `65,1%` |
| `NB816` | `local_aper3_color_corr` | `100 / 109` | `-0,0364` | `0,2070` | `0,469` | `-0,1579` | `0,4844` | `0,657` | `44,4%` |

## Figura inspecionada

![Validação NB711 e NB816](nb711_nb816_calibration_validation.png)

## Limitações

- `Subaru_Suprime.i.dat` (banda larga `i+`) não está preservado em `Graphs/filtros/`, exigindo o uso explícito da largura de literatura `1389,0 Å` (Taniguchi+2007 / Capak+2007), sinalizada em todas as saídas.
- A Tabela A1 pública do SC4K usa fotometria nativa e uma largura efetiva de `NB711` (~`58 Å`) menor que `W_eff = 78,40 Å` (`FWHM = 72,34 Å`) da curva preservada, explicando o deslocamento sistemático de `+0,120 dex` na própria prova matemática da Tabela A1 (`table_a1_self_consistency`).
- Em galáxias extremamente vermelhas ou com quebra de Lyman (`r+ - i+` ou `i+ - z+ ~ 2`), a regressão linear ajustada no locus de campo brilhante (`20 <= NB <= 24`) extrapola para fora do domínio densamente amostrado e deve ser tratada apenas como piloto calibrado qualificado.

## Reprodução

```powershell
$env:MPLCONFIGDIR="$env:TEMP\mpl_check"
.\.venv\Scripts\python.exe -B runs\narrowband_nb711_nb816_calibrated_v1\audit_inputs.py
.\.venv\Scripts\python.exe -B runs\narrowband_nb711_nb816_calibrated_v1\run_calibration_pilot.py
```

Confirmar `validated_stage1a_audit` em [audit_inputs.txt](audit_inputs.txt), `validated_nb711_nb816_pilot` em [run_calibration_pilot.txt](run_calibration_pilot.txt), [inputs.sha256](inputs.sha256) e [outputs.sha256](outputs.sha256).
