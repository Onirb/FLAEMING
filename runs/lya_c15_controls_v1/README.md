# C1.5.1–3 · Banda, contínuo e centragem

Diário científico de 13/12/2026. Extensão local do Track B. Sem treino, ajuste de limiar ou publicação.

**Fato.** Em 261 controles pareados, g+ central leva a 232 positivos no original e 248 em A. Com o mesmo incremento somado em GRI e dividido igualmente entre canais, são 179 e 207. Mesmo mantendo g+ e acrescentando a mesma quantidade a r+ e i+, são 209 e 229. Nos LAEs, restaurar g+ após subtração reproduz 210 e 223 positivos. [Resultados por condição](summary.csv).

**Inferência.** O contraste cromático e a posição do sinal afetam as decisões. Nos LAEs originais, g+ menos r+ dá +5,36 pp com IC95% [−0,38, 11,11]. Em A dá +21,46 pp [15,71, 27,20]. A resposta a r+ depende da representação. A intervenção altera simultaneamente a PSF, a textura e o ruído entre representações. Estes testes não identificam uma linha espectral nem demonstram que a CNN distingue Lyα de outro excesso central de igual aparência.

**Decisão.** Manter as duas referências e destacar a sensibilidade a r+ nas próximas análises. Restringir a conclusão aos sinais compactos testados. A avaliação de escala intrínseca, a estratificação física e os testes de ruído ficam separados.

![Resultados](controls.png)

## Protocolo

- [C1.4](../lya_c14_line_v1/README.md) fornece imagens lineares, centros WCS, doadores e componentes compactas derivadas da [projeção fotométrica C1](../lya_c1_photometry_v1/README.md). [C1.3](../lya_c13_psf_match_v1/README.md) fornece os kernels e a seleção de 74 estrelas de construção para as PSFs. Ref conserva a resolução original, A aproxima as três bandas da PSF de g+.
- 294 HETDEX e 267 controles. A análise principal usa os 261 pares com projeção exclusiva em g+. Dos 267 pares, três também têm resposta em r+ e três não têm sinal. Outros 27 LAEs sem par entram apenas no resumo all. Na sensibilidade valid, excluí 11 pares com resíduo de abertura negativo no LAE após subtração compacta. Nos 250 restantes, g+ continua acima do contínuo 1× nos controles (223 contra 176 no original, 240 contra 203 em A). [Coorte](cohort.csv).
- off corresponde à imagem sem injeção nos controles e à subtração compacta integral nos LAEs. native repõe a componente original nos LAEs e injeta a projeção do doador nos controles. Nos pares principais native e g são idênticos. A seleção dos controles e possíveis LAEs não confirmados impedem interpretar suas taxas positivas como falsos positivos populacionais.
- Em cada objeto usamos a soma das densidades de fluxo da componente C1.4 capturada dentro do recorte, em nJy. Em g, r e i alocamos todo o sinal a uma banda por vez. flat divide a soma por três, flat3 injeta a soma em cada banda. São modelos de contínuo plano em fν na abertura, sem ajuste de SED. Essa soma não é a energia integrada nos filtros. As PSFs de cada banda são normalizadas no recorte antes do Lupton. Igualar nJy não iguala S/N, pico ou brilho JPEG.
- d2, d4 e d8 deslocam apenas a componente g+ em ±x e ±y por 2, 4 e 8 pixels a 0,15″/px. Construção em janela maior seguida de normalização no campo de 32×32, para isolar o efeito da posição. Isso compensa o fluxo perdido nas bordas. Os resultados são médias das quatro decisões binárias por objeto. As contagens médias podem ser fracionárias. [Direções](directions.csv). A resposta a 0,30″ é pequena e nem sempre monotônica.
- A 1,20″, a queda média nos controles foi 9,87 pp [6,80, 13,22] no original e 8,24 pp [5,46, 11,21] em A. Nos LAEs, 6,99 pp [4,41, 9,87] e 10,25 pp [7,18, 13,60]. [Contrastes](contrasts.csv) usam g central menos cada cenário. Intervalos percentis de 95% em 5.000 reamostragens pareadas por objeto dentro de cada grupo, semente 20261213. Sem correção por múltiplos testes ou propagação de incerteza da PSF, fluxos ou centragem. Nenhuma fonte ganha peso por ter quatro direções.

## Validação e reprodução

[run.py](run.py) verifica [hashes](inputs.sha256), somas injetadas, equivalência pixel a pixel e decisões off/native com C1.4 e ausência de efeitos nos sinais nulos. Foram 561 × 19 × 2 = 21.318 inferências com Lupton i,r,g, stretch 5, Q 8, JPEG /255 e [checkpoint](../controlled_32x32_baseline_v1/outputs/model.keras) congelado, classe 1 LAE por argmax. Hash do checkpoint e assinatura dos pesos conferidos antes e depois. [Versões e execução em CPU](run.txt). [Predições](predictions.csv) · [Resultados individuais](per_source.csv) · [Assinaturas](outputs.sha256).

Em pasta nova com os dois scripts, use o Python científico do projeto e substitua PROJETO pela raiz que contém runs. O relatório verifica o marcador validated em run.txt.

~~~text
python -B run.py PROJETO > run.txt 2>&1
python -B report.py > report.txt 2>&1
~~~

