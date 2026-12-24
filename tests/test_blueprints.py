"""The shipped blueprints are valid Home Assistant blueprints."""

from __future__ import annotations

import json
from pathlib import Path

from homeassistant.components.automation.config import AUTOMATION_BLUEPRINT_SCHEMA
from homeassistant.components.blueprint.models import Blueprint, BlueprintInputs
from homeassistant.core import HomeAssistant
from homeassistant.setup import async_setup_component
from homeassistant.util.yaml import load_yaml_dict
import pytest
from pytest_homeassistant_custom_component.common import async_mock_service

BLUEPRINTS = sorted((Path(__file__).parent.parent / "blueprints/automation/homeai").glob("*.yaml"))


@pytest.mark.parametrize("path", BLUEPRINTS, ids=lambda p: p.name)
def test_blueprint_is_valid(path: Path) -> None:
    blueprint = Blueprint(load_yaml_dict(str(path)), expected_domain="automation", schema=AUTOMATION_BLUEPRINT_SCHEMA)
    assert blueprint.name.startswith("HomeAI")
    assert blueprint.inputs


@pytest.mark.parametrize(
    ("inputs", "expected"),
    [
        ({}, {"color": [255, 140, 0]}),
        ({"color_3": [255, 0, 0], "icon_3": "1234"}, {"color": [255, 0, 0], "icon": "1234"}),
    ],
)
async def test_awtrix_colour_and_icon_per_severity(hass: HomeAssistant, inputs: dict, expected: dict) -> None:
    [path] = [p for p in BLUEPRINTS if "awtrix" in p.name]
    blueprint = Blueprint(load_yaml_dict(str(path)), expected_domain="automation", schema=AUTOMATION_BLUEPRINT_SCHEMA)
    config = BlueprintInputs(
        blueprint, {"use_blueprint": {"path": path.name, "input": {"prefix": "clock", **inputs}}}
    ).async_substitute()
    config.pop("blueprint", None)
    published = async_mock_service(hass, "mqtt", "publish")
    assert await async_setup_component(hass, "automation", {"automation": config})
    await hass.async_block_till_done()
    hass.bus.async_fire("homeai_notification", {"state": "active", "severity": 3, "title": "Window open"})
    await hass.async_block_till_done()
    [call] = published
    assert call.data["topic"] == "clock/notify"
    payload = json.loads(call.data["payload"]) if isinstance(call.data["payload"], str) else call.data["payload"]
    assert payload == {"text": "Window open", "duration": 15, "hold": False, "rainbow": False, **expected}
