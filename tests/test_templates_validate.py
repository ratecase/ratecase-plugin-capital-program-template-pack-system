"""All five shipped templates parse + validate against the pydantic schema."""
from __future__ import annotations

import pytest

from ratecase_plugin_capital_program_template_pack_system.loader import (
    list_template_files,
    load_all_templates,
    load_template,
)
from ratecase_plugin_capital_program_template_pack_system.schemas import (
    CapitalProgramTemplate,
)

EXPECTED_SLUGS = (
    "ami-smart-meter",
    "cyber-endpoint",
    "it-modernization",
    "pole-replacement",
    "wildfire-mitigation",
)


class TestTemplatesValidate:
    def test_five_yaml_files_present(self):
        files = list_template_files()
        stems = sorted(p.stem for p in files)
        assert stems == list(EXPECTED_SLUGS), (
            f"expected exactly {EXPECTED_SLUGS} YAML files, got {stems}"
        )

    @pytest.mark.parametrize("slug", EXPECTED_SLUGS)
    def test_each_template_parses(self, slug):
        path = next(p for p in list_template_files() if p.stem == slug)
        tmpl = load_template(path)
        assert isinstance(tmpl, CapitalProgramTemplate)
        assert tmpl.template_slug == slug
        # display_name and category should be non-empty
        assert tmpl.display_name.strip()
        assert tmpl.default_category_slug.strip()
        # program narrative should be present
        assert len(tmpl.program.narrative.strip()) >= 50

    def test_load_all_returns_five_in_slug_order(self):
        tmpls = load_all_templates()
        assert [t.template_slug for t in tmpls] == list(EXPECTED_SLUGS)


class TestTemplateContentExpectations:
    """Spot-check the structural promises the prompt p5-00 makes about
    each template (project counts, recurring vs one-time, KPI defaults).
    """

    def _by_slug(self, slug):
        return next(
            t for t in load_all_templates() if t.template_slug == slug
        )

    def test_wildfire_has_five_starter_projects(self):
        t = self._by_slug("wildfire-mitigation")
        assert len(t.default_capital_projects) == 5
        assert t.program.program_type == "mixed"
        # Every project carries at least one driver and a benefit narrative.
        for p in t.default_capital_projects:
            assert p.drivers
            assert p.customer_benefit.strip()

    def test_ami_has_three_starter_projects(self):
        t = self._by_slug("ami-smart-meter")
        assert len(t.default_capital_projects) == 3
        assert t.program.program_type == "one_time"

    def test_cyber_has_two_starter_projects(self):
        t = self._by_slug("cyber-endpoint")
        assert len(t.default_capital_projects) == 2

    def test_pole_replacement_is_recurring_single_project(self):
        t = self._by_slug("pole-replacement")
        assert t.program.program_type == "recurring"
        assert len(t.default_capital_projects) == 1
        # Recurring KPI defaults: typical unit cost + annual volume.
        proj = t.default_capital_projects[0]
        assert proj.typical_unit_cost_cents is not None
        assert proj.typical_annual_volume is not None

    def test_it_modernization_has_four_starter_projects(self):
        t = self._by_slug("it-modernization")
        assert len(t.default_capital_projects) == 4


class TestRejectsMalformedTemplates:
    """Schema must fail loudly on missing required fields or bad shapes."""

    def test_extra_keys_rejected(self):
        from pydantic import ValidationError

        with pytest.raises(ValidationError):
            CapitalProgramTemplate.model_validate(
                {
                    "template_slug": "x",
                    "display_name": "X",
                    "version": "1.0.0",
                    "default_category_slug": "x",
                    "program": {"narrative": "n" * 60},
                    "default_capital_projects": [],
                    "what_is_this": "should-be-rejected",
                }
            )

    def test_bad_slug_rejected(self):
        from pydantic import ValidationError

        with pytest.raises(ValidationError):
            CapitalProgramTemplate.model_validate(
                {
                    "template_slug": "Bad Slug With Spaces",
                    "display_name": "X",
                    "version": "1.0.0",
                    "default_category_slug": "x",
                    "program": {"narrative": "n" * 60},
                }
            )

    def test_bad_version_string_rejected(self):
        from pydantic import ValidationError

        with pytest.raises(ValidationError):
            CapitalProgramTemplate.model_validate(
                {
                    "template_slug": "x",
                    "display_name": "X",
                    "version": "not-a-semver",
                    "default_category_slug": "x",
                    "program": {"narrative": "n" * 60},
                }
            )
