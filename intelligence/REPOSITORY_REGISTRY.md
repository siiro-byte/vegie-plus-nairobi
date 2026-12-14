# Optional research repositories
Public upstream references checked through search results on 2026-12-12 EAT; descriptions verified against indexed upstream documentation. References only, not installations, integrations or runtime tests. The governing [research procedure](../VEGIEPLUS_RESEARCH.md) and [access register](../RESEARCH_CONNECTIONS_REGISTER.md) take precedence.

| Repository | Proposed use | Prerequisites and limitations |
|---|---|---|
| https://github.com/dgtlmoon/changedetection.io | Detect public price, availability and tender page changes | Approved hosting/runtime, lawful access, security and alert deduplication; changes are leads, not verified facts |
| https://github.com/scrapy/scrapy | Extract permitted public product/market data | Python, site-specific selectors, terms/robots and rate-limit review, test fixtures and validation |
| https://github.com/frictionlessdata/frictionless-py | Validate tabular price and research datasets | Python, explicit schemas and non-sensitive test data; cannot verify factual truth |
| https://github.com/gboeing/osmnx | Analyze road networks and candidate delivery areas | Python, OpenStreetMap data/licence and service limits, route validation; not a live traffic or rider-price source |

Before use inspect pinned upstream release, licence, dependencies, security, data terms, costs and environment. Obtain owner approval for a limited reversible test, test accuracy and failure handling, document rollback. No cloning, installing, automation or external service activation under this registry alone. Prefer existing manual research and validation when sufficient.

## Geographic underserved-market analysis references (2026-12-15 EAT)

| Repository | Proposed use | Prerequisites and limitations |
|---|---|---|
| https://github.com/uber/h3 | Hierarchical hexagonal spatial indexing for comparable aggregate geographic cells and service-gap mapping | Verified upstream public description via search; requires approved runtime, chosen resolution, lawful geocoded aggregate data and spatial validation. Does not provide Uber Eats orders or any platform customer data. |
| https://github.com/qgis/QGIS | GIS visualization of population, merchant coverage, supply routes and candidate delivery zones | Public upstream page retrieved; requires separate approved installation/runtime, licensed datasets, coordinate reference system and map validation. Maps are not purchase evidence. |

References only. Existing approval, dependency, license, cost, testing and rollback gates apply; no cloning, installation, paid calls, execution or integration authorized. Manual evidence checks remain the default.
