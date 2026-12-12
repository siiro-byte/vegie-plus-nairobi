# Vegie Plus Nairobi
Also known as Vegetables Nairobi. Nairobi-based produce supply for households and organizations.

**Status:** documentation baseline; not authorization to launch, quote prices or issue live billing documents.

## Start here
Read [MASTER_GUIDE.md](MASTER_GUIDE.md) for the business mandate, commercial intelligence objectives and governance, then [START.md](START.md) for task routing and applicable policies. This repository is the private source of truth for approved policies and reusable masters; it is not a customer database, live order system or accounting system. It supports evidence-based business development, procurement, pricing, profitability and operational decisions for B2B and B2C customers.

## Layout
- [MASTER_GUIDE.md](MASTER_GUIDE.md) — governing business mandate, research standards and execution controls.
- [START.md](START.md) — mandatory entry point and task routing.
- [brand/BRAND_GUIDE.md](brand/BRAND_GUIDE.md) — identity, positioning and tone.
- [brand/CUSTOMER_COMMUNICATION.md](brand/CUSTOMER_COMMUNICATION.md) — service language and communication rules.
- [pricing/PRICING_POLICY.md](pricing/PRICING_POLICY.md) — two-tier pricing and approvals.
- [pricing/ZUCCHINI_BENCHMARK.csv](pricing/ZUCCHINI_BENCHMARK.csv) — preserved source-specific evidence, not a mandatory benchmark.
- [pricing/PRICE_GAUGING.md](pricing/PRICE_GAUGING.md), [tools/price_gauge.py](tools/price_gauge.py) and [market price log](pricing/MARKET_PRICE_LOG.csv) — tested offline price/weight calculator and independent regular-price methodology; no automatic execution.
- [pricing/RATE_CARD.csv](pricing/RATE_CARD.csv) — blank internal rate-card schema.
- [pricing/MARGIN_AND_SHRINKAGE.md](pricing/MARGIN_AND_SHRINKAGE.md) — cost, yield, credits and margin model.
- [operations/DELIVERY_ZONES.md](operations/DELIVERY_ZONES.md) — proposed coverage and unconfirmed terms.
- [operations/ORDER_MANAGEMENT.md](operations/ORDER_MANAGEMENT.md) — intake, confirmation and fulfilment.
- [operations/QUALITY_AND_WEIGHT_CONTROL.md](operations/QUALITY_AND_WEIGHT_CONTROL.md) — receiving, net weight and packaging.
- [operations/DISPATCH_PROCEDURES.md](operations/DISPATCH_PROCEDURES.md) — release and delivery checks.
- [operations/CREDITS_AND_RETURNS.md](operations/CREDITS_AND_RETURNS.md) — short weight, quality, delays and resolution.
- [operations/BILLING_POLICY.md](operations/BILLING_POLICY.md) — quotation, invoice, receipt and reconciliation.
- [legal/REGISTRATION_AND_COMPLIANCE.md](legal/REGISTRATION_AND_COMPLIANCE.md) — obligations to verify before trading.
- [legal/FOOD_SAFETY.md](legal/FOOD_SAFETY.md) — hygiene and staff readiness.
- [legal/COMPLIANCE_REGISTER.csv](legal/COMPLIANCE_REGISTER.csv) — blank verification register.
- [legal/LAUNCH_CHECKLIST.md](legal/LAUNCH_CHECKLIST.md) — release gates.
- [templates/DELIVERY_NOTE.md](templates/DELIVERY_NOTE.md), [templates/PROFORMA_INVOICE.md](templates/PROFORMA_INVOICE.md), [templates/INVOICE.md](templates/INVOICE.md), [templates/RECEIPT.md](templates/RECEIPT.md) — blank masters only.
- [CHANGELOG.md](CHANGELOG.md) — policy revision history; .gitignore excludes common sensitive working files.

## Commercial research infrastructure
- [VEGIEPLUS_RESEARCH.md](VEGIEPLUS_RESEARCH.md) — research sequence, coverage, freshness and decision outputs.
- [SOURCES.md](SOURCES.md) — living produce-business source directory; availability limits visible.
- [RESEARCH_CONNECTIONS_REGISTER.md](RESEARCH_CONNECTIONS_REGISTER.md) — access and cost boundaries.
- [RESEARCH_TOOLS_AND_SKILLS.md](RESEARCH_TOOLS_AND_SKILLS.md) — selective shared method references.
- [GEMINI.md](GEMINI.md) and [GEMINI_RESEARCH_RULES.md](GEMINI_RESEARCH_RULES.md) — independent agent routing.
- [intelligence/RESEARCH_LOG.csv](intelligence/RESEARCH_LOG.csv) — blank non-sensitive findings schema; not a transaction database.
- [REPOSITORY_TEST_REPORT.md](REPOSITORY_TEST_REPORT.md) — validation scope and evidence gaps.

## Commercial specializations
- [Market intelligence](intelligence/MARKET_INTELLIGENCE.md), [competitive intelligence](intelligence/COMPETITIVE_INTELLIGENCE.md) and [supply-chain risk](intelligence/SUPPLY_CHAIN_RISK.md).
- [Supplier sourcing](procurement/SOURCING_POLICY.md) and [opportunity discovery](sales/OPPORTUNITY_DISCOVERY.md).
- [Market validation](strategy/MARKET_VALIDATION.md), [unit economics](finance/UNIT_ECONOMICS.md), and [blank decision register](strategy/DECISION_REGISTER.csv).
These are decision-support methods only. No live commercial, procurement, credit or tax approval is implied.

## Placeholder register
Replace descriptive bracketed placeholders only with verified evidence and owner approval. Never interpret an unknown price, cost, tax, fee or allowance as zero. Use kg, g, bunch or pack consistently; never convert packs or bunches to weight without verified net content.

Before live use, confirm:
- Legal trading identity, registration, tax treatment, county and applicable food and scale requirements, validity, fees, official references and evidence.
- Owner, authorized roles, supplier standards, contacts, complaint handling and approval limits.
- Comparable verified regular prices from at least three independent seller groups, evidence dates, SKU grades and verified net weights, acquisition cost, shrinkage, credit reserves, approved margin/rounding/freshness parameters, approved retail rates and review cadence.
- Actual zone boundaries, rider and customer fees, minima, free delivery thresholds, cut-offs and delivery windows.
- Payment terms, document numbering, tax/electronic invoicing requirements, approved payment channels, credit handling and dispatch capacity.

Do not fill live customer details into repository masters. Duplicate a master into approved secure business storage for each transaction. No credentials, customer contacts, receipts, real orders, supplier confidential evidence or staff medical records in Git. .gitignore is a guardrail, not a security guarantee.

Operational release requires all applicable launch checks and explicit owner sign-off. Use a new Git commit for each approved policy revision; record changes in CHANGELOG.md.
