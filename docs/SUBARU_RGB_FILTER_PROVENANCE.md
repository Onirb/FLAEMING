# Filtros Subaru usados na representação RGB

## Correção de instrumento

Os arquivos históricos usados pelo pipeline são mosaicos COSMOS de **Subaru/Suprime-Cam** com PSF compatibilizado. Eles não são mosaicos HSC. Isso é demonstrado pelos caminhos `Subaru/matched_psf/{gp,rp,ip}` e pelos nomes de arquivo `subaru_<filtro>_matched-psf_<tile>_sci_20.fits` no notebook `Codes/RGBGeneration.ipynb`.

## Canais usados pela CNN

| FITS Subaru/Suprime-Cam | Posição em `make_lupton_rgb` | Canal na imagem final |
| --- | --- | --- |
| `ip` / i+ | primeiro argumento | vermelho |
| `rp` / r+ | segundo argumento | verde |
| `gp` / g+ | terceiro argumento | azul |

O notebook aplica `make_lupton_rgb(i, r, g)`. O filtro `zp` foi recortado em células exploratórias, mas não entra nas células finais que geram os JPEGs RGB GRI usados pelo classificador.

## Como as imagens foram produzidas

1. `MapMatched.csv` liga a posição de cada fonte ao tile do mosaico.
2. Para cada fonte e cada banda, o notebook abre o FITS do tile correspondente e usa `SkyCoord` + `Cutout2D` para extrair um recorte de 32x32 pixels.
3. O WCS do recorte é gravado no cabeçalho do FITS de saída.
4. Os três recortes são combinados pela transformação de Lupton e salvos como JPEG RGB para COSMOS/nLAE e SC4K/LAE.

O mapa dos tiles foi construído a partir de 144 imagens de 4096 pixels. O notebook usa uma malha de 4008 pixels ao produzir o mapa, evitando ambiguidade nas regiões de sobreposição dos tiles.

## Relação com Lyα

Os canais RGB são broad-band fixos; a posição observada de Lyα muda com o redshift. Portanto, a CNN não recebe uma imagem narrowband de Lyα. Qualquer sinal da linha nos RGB depende da slice e da transmissão da banda. A tabela e figura produzidas por `scripts/build_rgb_lya_coverage_map.py` são um mapa de interpretação, não fotometria de linha.

Para fluxos ou EW físicos, devem ser usadas curvas de transmissão e a fotometria narrow/intermediate-band correta para cada fonte.
