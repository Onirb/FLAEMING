"""Compare COSMOS photo-z with historical SC4K selection strata."""
from __future__ import annotations
import json
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

PROJECT=Path(__file__).resolve().parents[1]
RUN=PROJECT/'runs'/'sc4k_photoz_vs_narrowband_v1'

def main():
    if RUN.exists(): raise FileExistsError(RUN)
    cfg=json.loads((PROJECT/'config'/'paths.local.json').read_text())
    root=Path(cfg['research_root'])
    df=pd.read_csv(root/'data/REGRESSION/tables/PredictionDATAFRAME.csv',usecols=['ID','SC4K','Band','redshift','lp_zBEST'])
    usable=df.dropna(subset=['lp_zBEST']).copy()
    RUN.mkdir(parents=True)
    fig,ax=plt.subplots(figsize=(10,7))
    for band,part in usable.groupby('Band',sort=True):
        ax.scatter(part.lp_zBEST,part.redshift,s=15,alpha=.55,label=f'{band} (n={len(part)})')
    ax.plot([2,6],[2,6],color='black',linestyle='--',linewidth=1.4,label='lp_zBEST = z SC4K')
    ax.set(xlim=(2,6),ylim=(2,6),xlabel='lp_zBEST (COSMOS)',ylabel='rótulo de slice SC4K',title='SC4K: foto-z COSMOS versus estrato histórico')
    ax.grid(alpha=.25); ax.legend(bbox_to_anchor=(1.02,1),loc='upper left',fontsize=8); fig.tight_layout(); fig.savefig(RUN/'lp_zBEST_vs_redshift_sc4k.png',dpi=200,bbox_inches='tight'); plt.close(fig)
    summary=usable.groupby(['Band','redshift']).agg(n=('ID','size'),photoz_median=('lp_zBEST','median'),photoz_p16=('lp_zBEST',lambda s:s.quantile(.16)),photoz_p84=('lp_zBEST',lambda s:s.quantile(.84))).reset_index()
    summary.to_csv(RUN/'per_band_summary.csv',index=False)
    (RUN/'README.md').write_text(f'# SC4K photo-z versus estrato histórico\n\nInput: 3,316 SC4K/COSMOS LAEs. `lp_zBEST` is present for {len(usable)} sources; {len(df)-len(usable)} missing values are excluded, never imputed. `redshift` é o rótulo de slice atribuído manualmente por `Band` no notebook histórico, não um redshift individual de referência.\n',encoding='utf-8')
    print(json.dumps({'rows_total':len(df),'rows_plotted':len(usable),'missing_photoz':len(df)-len(usable),'run':str(RUN)},ensure_ascii=False))
if __name__=='__main__': main()
