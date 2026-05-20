# ratecase-plugin-capital-program-template-pack-system

System Capital Program template pack for RateCase Pro (prompt p5-00).

Ships five PM-authorable Capital Program scaffolds the tenant's
Add-Program flow offers out of the box:

| Slug                    | Display name                       | Default category       |
| ----------------------- | ---------------------------------- | ---------------------- |
| `wildfire-mitigation`   | Wildfire Mitigation Program        | wildfire-mitigation    |
| `ami-smart-meter`       | AMI Smart Meter Deployment         | grid-modernization     |
| `cyber-endpoint`        | Cybersecurity Endpoint Hardening   | cybersecurity          |
| `pole-replacement`      | Pole Replacement (Recurring)       | distribution-reliability |
| `it-modernization`      | IT Systems Modernization           | it-modernization       |

Each template materializes:

* a Capital Program (program_type, default_period_years, narrative)
* one or more Capital Projects (drivers, alternatives, customer benefit,
  cost-model defaults)
* references (optional) to companion RFI / testimony packs by slug

## Why a lib, not a tenant code block?

This package is the libs-ships-content principle applied to Capital
Programs. PMs and SMEs author template YAML and ship a new lib version
without touching tenant code. See
[docs/02-architecture/ecosystem-roles.md](../../docs/02-architecture/ecosystem-roles.md).

## Tier policy

`default_for_tiers = STARTER` — bundled on every paying tier. Future
per-jurisdiction or industry-specific packs may ship as separate libs
with narrower tier gates.

## Adding a new template

1. Drop a new YAML file in
   `src/ratecase_plugin_capital_program_template_pack_system/templates/`
   matching the `CapitalProgramTemplate` shape in `schemas.py`.
2. Add the slug to the `_TEMPLATE_SLUGS` tuple in `plugin.py` (preserves
   ordering across deploys).
3. Bump the lib's pyproject.toml patch version, add a CHANGELOG entry,
   tag, push.

That's it — no tenant deploy needed.
