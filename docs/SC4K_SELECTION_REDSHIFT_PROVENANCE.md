# Proveniência da coluna `redshift` SC4K

## Resultado da auditoria

No notebook histórico `Codes/SELECTION.ipynb`, a coluna `redshift` do conjunto
SC4K não foi importada como uma medida individual. A célula 19 cria-a por um
mapeamento manual `Band -> redshift`, baseado no artigo SC4K, antes da seleção
dos nLAEs. Ela foi usada para estratificar a amostra em bins largos junto com a
magnitude i+.

Assim, os valores repetidos `2.2`, `2.5`, `3.1`, `3.9`, `4.7`, `4.8`, `5.4` e
`5.7` são rótulos de slice/estratificação. Não devem ser chamados de redshift
espectroscópico individual nem usados como calibração direta de `lp_zBEST`.

## Intervalos específicos preservados

A célula 102 do mesmo notebook registra os intervalos por filtro abaixo:

| Banda | Intervalo z registrado |
| --- | --- |
| NB392 | 2.20--2.24 |
| IA427 | 2.42--2.59 |
| IA464 | 2.72--2.90 |
| IA484 | 2.92--3.10 |
| IA505 | 3.07--3.26 |
| NB501 | 3.08--3.16 |
| IA527 | 3.30--3.50 |
| IA574 | 3.63--3.85 |
| IA624 | 4.00--4.16 |
| IA679 | 4.39--4.57 |
| IA709 | 4.53--4.72 |
| IA738 | 4.67--4.87 |
| NB711 | 4.83--4.89 |
| IA767 | 4.81--5.01 |
| IA827 | 5.64--5.92 |
| NB816 | 5.65--5.75 |

## Consequência para os artefatos atuais

Os gráficos e matrizes que comparam `lp_zBEST` aos valores armazenados de
`redshift` continuam úteis como descrição da compatibilidade entre o photo-z e
os estratos de seleção históricos. Eles não são uma calibração física de
redshift e não sustentam uma probabilidade posterior para candidatos COSMOS.

Para uma análise física por fonte, o próximo insumo é a tabela pública SC4K
com o redshift de seleção/medido apropriado, ou uma coluna individual que possa
ser ligada de forma verificável aos IDs preservados.

## Regra adotada para a retomada

- **Reprodução histórica:** continuar a usar `historical_selection_stratum`.
  Ele é parte da amostragem e não será reescrito.
- **Diagnósticos novos dependentes de filtro:** usar
  `sc4k_public_nominal_filter_redshift` a partir da tabela pública SC4K Table
  A1, mantendo a ressalva de que é nominal por filtro.
- **Afirmações por fonte:** exigir uma medida individual com proveniência
  própria; nenhum dos dois campos acima pode ser apresentado como redshift
  espectroscópico individual.
