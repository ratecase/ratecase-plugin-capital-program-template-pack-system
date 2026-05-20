"""CapitalProgramTemplatePackPlugin — RateCasePlugin wrapper.

Mirrors the project-template-pack-system lib pattern: the actual
content lives in YAML files under ``templates/``, the plugin class
is a thin metadata + ``get_capital_program_templates()`` shell so the
admin catalog + tenant runtime installer can introspect without
parsing the (heavier) YAML payloads.
"""
from __future__ import annotations

from typing import Any, Dict, List, Optional

from ratecase_plugin_core import (
    HostContext,
    PluginCapability,
    PluginMetadata,
    RateCasePlugin,
    TierDefaultPolicy,
)


class CapitalProgramTemplatePackPlugin(RateCasePlugin):
    """Five system Capital Program templates: Wildfire / AMI / Cyber /
    Pole / IT Modernization.

    Tier policy: bundled on every paying tier. Capital Program
    scaffolding is table-stakes for utility rate-case preparation, not
    an upsell. Future per-jurisdiction or industry-specific Capital
    Program packs can ship as separate libs with narrower tier gates.
    """

    PLUGIN_NAME = "capital-program-template-pack-system"
    VERSION = "0.1.0"
    # Plugin sub-type — the tenant runtime's sync handler dispatch table
    # routes templates of this type into the ``capital_program_templates``
    # table (vs ``project_templates`` / ``compliance_templates`` / etc.)
    plugin_type = "capital_program_template"

    def __init__(self) -> None:
        self._context: Optional[HostContext] = None

    @property
    def metadata(self) -> PluginMetadata:
        return PluginMetadata(
            name=self.PLUGIN_NAME,
            version=self.VERSION,
            display_name="Capital Program Template Pack (System)",
            description=(
                "Five ready-to-install Capital Program scaffolds the "
                "Add-Program flow offers out of the box (Wildfire "
                "Mitigation, AMI Smart Meter, Cybersecurity Endpoint, "
                "Pole Replacement, IT Modernization). PM-authorable "
                "via YAML; bundled with every paying tier."
            ),
            capabilities=[PluginCapability.BACKEND_SERVICES],
            default_for_tiers=TierDefaultPolicy.STARTER,
            addon_purchasable_for_tiers=[],
            minimum_package_version="1.0.0",
            required_services=[],
        )

    def setup(self, context: HostContext) -> None:
        self._context = context

    def get_capital_program_templates(self) -> List[Dict[str, Any]]:
        """Return all Capital Program templates as plain dicts.

        Lazy import — keeps the YAML parsing out of the import path
        until a sync handler actually asks for the templates.
        """
        from ratecase_plugin_capital_program_template_pack_system.loader import (
            load_all_templates_as_dicts,
        )

        return load_all_templates_as_dicts()
