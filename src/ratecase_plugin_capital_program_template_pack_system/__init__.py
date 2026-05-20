"""System Capital Program templates pack (p5-00).

Lifts the Capital Program scaffold catalog out of tenant code and into
a libs-distributed plugin. Ships five canonical templates the
Add-Program flow offers out of the box:

    * Wildfire Mitigation Program (mixed)
    * AMI Smart Meter Deployment (one-time)
    * Cybersecurity Endpoint Hardening (mixed)
    * Pole Replacement Recurring (recurring, with KPI defaults)
    * IT Systems Modernization (mixed)

The tenant runtime's CapitalProgramTemplateSyncHandler upserts each
row into the existing ``capital_program_templates`` table (with
``is_system=True`` + ``tenant_id=NULL``) so all tenants on the schema
pick up the lib-installed rows in place.
"""
from __future__ import annotations

from ratecase_plugin_capital_program_template_pack_system.plugin import (
    CapitalProgramTemplatePackPlugin,
)
from ratecase_plugin_capital_program_template_pack_system.schemas import (
    Alternative,
    CapitalProgramTemplate,
    DefaultCapitalProject,
    Program,
)

__version__ = "0.1.0"
__all__ = [
    "Alternative",
    "CapitalProgramTemplate",
    "CapitalProgramTemplatePackPlugin",
    "DefaultCapitalProject",
    "Program",
]
