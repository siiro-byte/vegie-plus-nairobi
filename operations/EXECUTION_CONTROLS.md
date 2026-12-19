# Operational execution controls

## Authority and scope
Apply [START.md](../START.md), [MASTER_GUIDE.md](../MASTER_GUIDE.md), the applicable specialist policies and the owner's separately approved execution scope. This document is a control framework, not proof of live execution or authorization to schedule, post transactions, spend, contact buyers, change terms, or publish.

## Private registers and actual cost capture
- Resolve the owner-authorized private operating register independently; verify access and visibility before any read or write. If unavailable or improperly shared, stop private data handling and report the gap. Never put private register links, business records, customer terms, credentials or personal information in this public repository or an unverified mirror.
- Keep canonical repository CSV masters header-only. Map private operational tabs to existing specialist schemas and preserve headers, formulas and pre-existing records.
- Capture actual procurement per receipt line: date, supplier, item, purchased and accepted net quantity and unit, actual cost and source evidence, attributable delivery/handling, wastage or rejection and order reference where verified. Check unique receipt, line and supplier identifiers. Unknowns remain blank/HOLD; catalogue buying prices or estimates do not establish actual costs.
- Daily delivery review: verify delivery evidence, actual receipts and expenses, match records without double-counting; record unresolved mismatches and missing evidence. No posting or changes to an accounting system without separate approval.
- Payment terms are owner-confirmed private arrangements; distinguish delivery date, credit days, expected payment date and actual cash receipt. When separately authorized, perform read-only review of invoice due dates and payment status against verified delivery dates and approved terms; flag exceptions and preserve private evidence without changing invoices or sending external reminders. Where individual invoices are excluded by the owner, use aggregate receivables only; do not retrieve, copy, reconcile, alter or send reminders about individual invoices. Verify aggregate source, currency, date and all pages; unknown balances stay unknown.

## Daily commercial intelligence completion gate
Follow the mandatory ordering and source coverage of [VEGIEPLUS_RESEARCH.md](../VEGIEPLUS_RESEARCH.md), [SOURCES.md](../SOURCES.md) and specialist routing in START. Before closing a run:
1. Record run identifier, EAT date, actual canonical revision and retrieved paths.
2. Document every applicable mandatory check, including each independent delivery platform, Zucchini change evidence, regulatory jurisdictions, market/supplier/logistics and relevant HR/distribution signals.
3. Classify each check as verified finding, checked/no material verified change, inaccessible, insufficient evidence or not applicable with reason. A missing source is not a negative finding.
4. Capture dated sources, comparison basis, verified weights, price changes, supported cause and seven-day outlook when applicable; flag stale or unverified evidence.
5. Check previous coverage and duplicate entries; append only verified new findings to authorized private registers and log coverage/gaps. If write access fails, report unsaved output rather than claiming logging completed.
6. Read back writes; report completion coverage, limitations, commercial implications and owner actions. Do not mark full completion when mandatory checks are missing. No paid calls, new schedule, outreach, rate release or commercial decision without explicit approval.

## Weekly operating reviews
- Profitability and debt: review the preceding completed week, authoritative aggregate revenue and collection totals, payment arrangements and aggregate receivables, actual receipt-backed matched produce costs, shrinkage, attributable logistics, handling, packaging and credits. Distinguish contribution from net profit. Hold unsupported metrics. Follow [finance/UNIT_ECONOMICS.md](../finance/UNIT_ECONOMICS.md).
- Business development: verify qualified opportunities, buyer identity and commerce fit, evidence of progress, contact access and logistics/economics; distinguish verified response, no response and unavailable sources. Use [sales/OPPORTUNITY_DISCOVERY.md](../sales/OPPORTUNITY_DISCOVERY.md). No outreach or commitments without separate approval.
- Reviews may be manual or specifically scheduled with owner approval. An active schedule, template, test fixture or completed documentation is not evidence of a successful operating run.

## Execution and recovery evidence
Use distinct statuses: NOT STARTED, SCHEDULED, IN PROGRESS, VERIFIED COMPLETE, PARTIAL/HOLD, BLOCKED. Store verified execution dates, source evidence, scope, readback results and owner decisions privately. Report critical failures immediately and stop the affected path. Bridge synchronization and independent agent execution require a separately approved feasibility test with valid access, verified commit identity, non-destructive rollback/version preservation, readback comparison and independent run evidence. Do not infer sync from GitHub success or from another agent's claim.
