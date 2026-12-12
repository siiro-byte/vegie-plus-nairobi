# Produce market intelligence
Status: research method only; no live commercial terms approved. Follow [master guide](../MASTER_GUIDE.md), [research procedure](../VEGIEPLUS_RESEARCH.md) and [source registry](../SOURCES.md).

## Coverage and method
For a broad briefing separately examine Nairobi retail and wholesale prices, supply/availability and grade, crop seasonality, household and institutional demand indicators, competing services and relevant input/logistics costs. Targeted assignments stay within scope. Inspect direct original sources; compare current observations with dated comparable history, retaining units, channel, location, grade, pack/net weight, currency and regular versus promotional prices. Use the existing benchmark and rate card schemas; never equate a wholesale quote with a retail price or infer pack weight. Treat reported scarcity, forecasts and buyer interest as leads until supported; a single observation does not establish a trend. Identify changes, potential causes and competing explanations; state coverage limitations.

## Output and action
Record finding, source, observation/check dates, comparable prior observation, absolute and percentage change where valid, confidence, implications for availability/cost/demand, proposed action and approval prerequisites. Use percent change only with a known nonzero comparable baseline. Label assumptions and scenarios. Review profitability using [pricing policy](../pricing/PRICING_POLICY.md) and [margin model](../pricing/MARGIN_AND_SHRINKAGE.md); no automatic price change, stock purchase or customer commitment. Use [research log](RESEARCH_LOG.csv) as a blank schema in approved storage. No personal or negotiated supplier data in Git.

## Current Price Indicators & Multi-Month Risk Signals
Use the separate [price-risk log](PRICE_RISK_LOG.csv) for vegetables, fruits, herbs, spices, flowers and imported/exported produce for Vegie Plus Nairobi (Kerarapon Road, Nairobi). Preserve the general RESEARCH_LOG.csv schema; the price-risk log is a header-only template in Git and may be populated with evidence-backed observations in approved storage only. Never use illustrative rows as live data.

### Current Price Movement Rules
- Use unique log IDs and YYYY-MM-DD check dates in East Africa Time (UTC+3). Record KES per explicitly specified unit (e.g., kg, bunch_100g, crate or hospitality pack); never assume net weight or pack size.
- Compare equivalent item, grade, unit, market, channel and regular/promotional terms with dated prior evidence. Calculate price_change_pct = ((curr_price_kes - prev_price_kes) / prev_price_kes) * 100, rounded to two decimals with a leading + or - sign, or 0.00 when unchanged. Set price_direction to up, down or flat consistently with the rounded change. If the comparable baseline is missing or zero, leave percentage and direction blank; do not fabricate a baseline.
- Use verified only when actual checks or confirmed sources support the observations, with a traceable source_url_or_ref; otherwise use unverified. Leave unknown prices and quality observations blank, distinguish observations from estimates and projections, and never invent prices, URLs, market figures or compliance claims.

### Forward Risk Horizons (Next Few Months)
- Short-term (1-2 months): assess immediate supply tightness, harvest flush or off-peak dips, local road/transit bottlenecks and near-term hospitality order exposure.
- Medium-term (3-6 months): assess seasonal rain/dry transitions, planting and harvest cycles, regional inflows and recurring cost pressure on margins.
- Use low, medium or high for each supported risk assessment; leave unsupported ratings blank and flag evidence gaps. Separate risk_drivers with semicolons, not bare commas; quote CSV fields containing commas, quotes or newlines according to standard CSV escaping. Document assumptions and supporting evidence for each risk horizon; projections are not confirmed future outcomes.
- Flag high ratings in either horizon for price-buffer review, substitution checks or supplier confirmation before locking commercial quotes. No automatic selling-price changes, purchases or customer commitments.
- Use existing source registry and direct, dated evidence; record access limitations, manual/spot-check dependencies and live-data gaps. No paid API use without owner approval. Do not add personal or negotiated supplier information to Git.
