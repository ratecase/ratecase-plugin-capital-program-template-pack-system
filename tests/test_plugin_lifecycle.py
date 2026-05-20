"""CapitalProgramTemplatePackPlugin lifecycle + metadata smoke tests."""
from __future__ import annotations

from ratecase_plugin_capital_program_template_pack_system import (
    CapitalProgramTemplatePackPlugin,
)


class TestPluginMetadata:
    def test_metadata_shape(self):
        plugin = CapitalProgramTemplatePackPlugin()
        meta = plugin.metadata
        assert meta.name == "capital-program-template-pack-system"
        assert meta.version == "0.1.0"
        assert meta.display_name == "Capital Program Template Pack (System)"
        assert meta.default_for_tiers.value == "starter"
        assert meta.required_services == []
        assert meta.addon_purchasable_for_tiers == []

    def test_plugin_type_attribute(self):
        # Lets the admin catalog + tenant sync-handler dispatch table
        # route this plugin's templates into the right tenant table.
        assert (
            CapitalProgramTemplatePackPlugin.plugin_type
            == "capital_program_template"
        )

    def test_setup_stores_context(self):
        plugin = CapitalProgramTemplatePackPlugin()
        plugin.setup(context=None)  # type: ignore[arg-type]
        assert plugin._context is None  # explicitly accepted None


class TestGetCapitalProgramTemplates:
    def test_returns_five_dicts(self):
        plugin = CapitalProgramTemplatePackPlugin()
        rows = plugin.get_capital_program_templates()
        assert len(rows) == 5
        for row in rows:
            assert isinstance(row, dict)
            # Required keys
            for key in (
                "template_slug",
                "display_name",
                "version",
                "default_category_slug",
                "program",
                "default_capital_projects",
            ):
                assert key in row, f"missing key {key!r} in {row}"

    def test_slugs_match_expected_set(self):
        plugin = CapitalProgramTemplatePackPlugin()
        rows = plugin.get_capital_program_templates()
        slugs = sorted(r["template_slug"] for r in rows)
        assert slugs == [
            "ami-smart-meter",
            "cyber-endpoint",
            "it-modernization",
            "pole-replacement",
            "wildfire-mitigation",
        ]

    def test_rows_are_serializable(self):
        """Tenant runtime stores these as JSON in capital_program_templates.
        Roundtrip through json to catch any non-serializable value."""
        import json

        plugin = CapitalProgramTemplatePackPlugin()
        rows = plugin.get_capital_program_templates()
        json.dumps(rows)  # must not raise
