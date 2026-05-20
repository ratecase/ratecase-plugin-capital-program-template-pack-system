"""YAML template loader.

Reads every ``*.yaml`` file under :data:`TEMPLATES_DIR` and validates
each against :class:`CapitalProgramTemplate`. The loader is invoked
lazily by the plugin (so tenant lifespan startup doesn't pay the YAML
parse cost until something actually asks for the templates) and at
test time by ``tests/test_templates_validate.py``.

Filename must match ``<template_slug>.yaml`` so deploy diffs and the
admin catalog stay easy to grep.
"""
from __future__ import annotations

from pathlib import Path
from typing import Dict, List

import yaml

from ratecase_plugin_capital_program_template_pack_system.schemas import (
    CapitalProgramTemplate,
)

TEMPLATES_DIR: Path = Path(__file__).parent / "templates"


def list_template_files() -> List[Path]:
    """Return every ``*.yaml`` file in the templates dir, sorted."""
    return sorted(TEMPLATES_DIR.glob("*.yaml"))


def load_template(path: Path) -> CapitalProgramTemplate:
    """Parse and validate a single template YAML file."""
    with path.open("r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh)
    tmpl = CapitalProgramTemplate.model_validate(data)
    # Defensive: filename stem must match template_slug so the lib is
    # easy to grep and the install path stays predictable.
    if path.stem != tmpl.template_slug:
        raise ValueError(
            f"Template file {path.name} has template_slug "
            f"{tmpl.template_slug!r} which does not match the filename "
            f"stem {path.stem!r}."
        )
    return tmpl


def load_all_templates() -> List[CapitalProgramTemplate]:
    """Load and validate every template, deterministic order by slug."""
    return [load_template(p) for p in list_template_files()]


def load_all_templates_as_dicts() -> List[Dict]:
    """Same as :func:`load_all_templates` but returns plain dicts so the
    tenant runtime can upsert each row without depending on this lib's
    pydantic schema.
    """
    return [t.model_dump(mode="python") for t in load_all_templates()]
