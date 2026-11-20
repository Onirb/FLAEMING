# Direct-flux broadband SED reproduction

## Fact

This run starts from the preserved 3,345-row legacy direct-flux snapshot and
retains the article policy that includes AGNs. The independently rebuilt
coordinate match has 3,346 rows; its one additional source is in IA464 and is
outside the four narrowband stacks. The legacy snapshot supplies the nine
direct `FLUX_APER3` broadband columns. Within each narrowband group, a source
is eligible if at least six of those nine fluxes are strictly positive. For
each filter the stack is the median over its positive fluxes, with uncertainty
`MAD/sqrt(N)`, then the complete stack is normalized by the median J flux.

**Sources:** Vale et al. (2025), section 3.1 and Figure 1;
`runs/historical_cosmos2_crossmatch_v1/`; `SC4K.csv`; `COSMOS2.csv`; and
`ELIGIBILITY_INTERPRETATION_AUDIT.md`.

## Inference

The table `group_summary.csv` directly tests whether the preserved historical
source release and the article's stated positivity rule reproduce the reported
source counts. Any residual count difference is a reproducibility finding about
source state or an unstated processing detail, not a physical SED result.

## Decision

Keep this as a nine-broadband direct-flux interpretation under the article AGN
policy. It is not an exact Figure 1 reproduction: neither nine bands nor all
33 available flux bands reproduce the published eligibility counts. Compare it
with the thesis-policy magnitude run only after clearly labelling policy,
photometric representation, and this unresolved eligibility criterion.
