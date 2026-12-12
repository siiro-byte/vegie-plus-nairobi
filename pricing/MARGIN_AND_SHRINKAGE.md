# Margin and shrinkage model
All inputs are unconfirmed until evidenced and approved. Calculate on a consistent sale-unit basis and a consistent tax basis (verified tax treatment). No assumed zero costs or taxes.

## Inputs
- Procurement cost per input unit: [verified procurement cost].
- Input-to-sale unit conversion: [verified conversion or same unit]. Never assume bunch or pack weights.
- Expected shrinkage fraction s: [approved shrinkage allowance], based on receiving, grading, spoilage and storage records. Valid range: nonnegative and less than one.
- Packaging per sale unit: [verified packaging cost].
- Handling per sale unit: [verified handling cost].
- Net delivery cost allocated per sale unit: [approved delivery cost allocation]. Avoid double-counting delivery recovered separately.
- Expected credit reserve per sale unit: [approved credit reserve], based on post-sale short-weight, quality and service credits; exclude pre-sale shrinkage already counted.
- Other attributable cost: [verified other cost or confirmed not applicable].
- Tier gross/contribution margin floor m: [approved tier margin floor]; label the measure as contribution margin if delivery, handling and credit reserves are included. Valid target fraction is nonnegative and less than one.

## Calculations
Normalize procurement cost to a comparable pre-shrinkage sale unit. Expected saleable yield = input units × (1 − s). Yield-adjusted procurement cost per sale unit = normalized procurement cost / (1 − s).
Expected unit contribution cost C = yield-adjusted procurement + packaging + handling + net delivery allocation + credit reserve + other attributable cost.
Contribution margin = (net selling price P − C) / P, for P > 0.
Minimum net selling price = C / (1 − m). Convert to displayed price using confirmed tax treatment, then apply approved rounding without breaching margin.
For Staples, price below the qualified independent regular-price median by [approved discount]; for Specialty, use [approved tolerance or premium]. Apply [price gauge](PRICE_GAUGING.md) using verified weights, independent market evidence, approved rounding and margin controls. If no price meets both constraints or equivalent pack weight parity, hold and escalate. Preserve full paid net weight; shrinkage is a procurement cost allowance, not a reduced sale weight.

## Reconciliation
Track actual receiving weight, saleable weight, discarded weight, returns, replacement costs and approved credits separately. Compare actual vs expected yield and margins at [review cadence]. Revise allowances only with evidence and approval. Do not use shrinkage as a reason to underdeliver paid weight. Record allocations consistently and reconcile credit reserves against actual issued credits.
