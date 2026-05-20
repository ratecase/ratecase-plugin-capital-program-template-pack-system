"""Pydantic schemas for Capital Program template YAML files.

Each YAML file under ``templates/`` is parsed and validated against
:class:`CapitalProgramTemplate` at import time. This catches malformed
templates at lib-build time instead of at tenant-install time.

Schema shape mirrors the prompt p5-00 spec:

    template_slug: kebab-case identifier (matches filename stem)
    display_name: human-friendly label
    version:      template content version (independent of lib version)
    default_category_slug: tenant capital_program_categories.slug to attach to
    program:      Capital Program dict (program_type, narrative, ...)
    default_capital_projects: list of starter Capital Project dicts
    rfi_pack_slug, testimony_pack_slug: optional companion-pack references
"""
from __future__ import annotations

from typing import List, Literal, Optional, Tuple

from pydantic import BaseModel, ConfigDict, Field

ProgramType = Literal["mixed", "recurring", "one_time"]
Driver = Literal[
    "safety",
    "reliability",
    "compliance",
    "growth",
    "modernization",
    "cybersecurity",
    "customer_experience",
    "environmental",
]


class Alternative(BaseModel):
    """A rejected-alternative entry for a Capital Project's justification."""

    model_config = ConfigDict(extra="forbid")

    name: str
    why_rejected: str
    # Optional cost ratio vs. the chosen alternative (e.g. 5.5x). Helps the
    # justification narrative quantify the trade-off.
    cost_multiplier: Optional[float] = Field(default=None, ge=0.0)


class DefaultCapitalProject(BaseModel):
    """A starter Capital Project shipped with a template."""

    model_config = ConfigDict(extra="forbid")

    name: str
    program_type: Optional[ProgramType] = None
    drivers: List[Driver] = Field(default_factory=list)
    customer_benefit: str = ""
    alternatives: List[Alternative] = Field(default_factory=list)

    # Cost-model defaults — exactly one of {typical_unit_cost_cents +
    # typical_annual_volume, typical_cost_range_cents} should be present,
    # but we don't enforce that here (the materializer chooses what to
    # carry into the cost-model row).
    typical_unit_cost_cents: Optional[int] = Field(default=None, ge=0)
    typical_annual_volume: Optional[int] = Field(default=None, ge=0)
    typical_cost_range_cents: Optional[Tuple[int, int]] = None


class Program(BaseModel):
    """Capital Program header that the template materializes."""

    model_config = ConfigDict(extra="forbid")

    program_type: ProgramType = "mixed"
    default_period_years: int = Field(default=4, ge=1, le=20)
    narrative: str


class CapitalProgramTemplate(BaseModel):
    """A single installable Capital Program template."""

    model_config = ConfigDict(extra="forbid")

    template_slug: str = Field(pattern=r"^[a-z0-9][a-z0-9-]*$")
    display_name: str
    version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    default_category_slug: str = Field(pattern=r"^[a-z0-9][a-z0-9-]*$")
    program: Program
    default_capital_projects: List[DefaultCapitalProject] = Field(default_factory=list)
    rfi_pack_slug: Optional[str] = None
    testimony_pack_slug: Optional[str] = None
