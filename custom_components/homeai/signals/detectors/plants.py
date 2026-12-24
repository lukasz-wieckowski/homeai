"""Plants (`plant.*`) with the soil moisture sensors behind them and their own lower limit."""

from __future__ import annotations

from dataclasses import dataclass
import re

from homeassistant.core import State
from homeassistant.helpers import entity_registry as er

from ...world import Role
from ..base import DetectionContext
from .util import UNAVAILABLE, device_of, setting, state

_MINIMUM = re.compile(r"(^|[-_])min[-_](soil[-_])?moisture$")
_UNITS = {
    "moisture": "%",
    "humidity": "%",
    "battery": "%",
    "conductivity": " µS/cm",
    "illuminance": " lx",
    "brightness": " lx",
    "co2": " ppm",
    "vpd": " kPa",
}
_DRY_FLAG = re.compile(r"(^|[-_.])(dry|needs?_water|low_(soil_)?moisture)([-_]|$)")


@dataclass(frozen=True, slots=True)
class Plant:
    entity_id: str
    device_id: str | None
    soil: str | None
    sensors: frozenset[str]
    minimum: float | None


def find_plants(ctx: DetectionContext) -> list[Plant]:
    soil_sensors = ctx.world.with_role(Role.SOIL_MOISTURE)
    out = []
    for entity_id in sorted(ctx.world.with_role(Role.PLANT)):
        s = state(ctx, entity_id)
        if s is None or s.state in UNAVAILABLE:
            continue
        device_id = device_of(ctx, entity_id)
        own = sorted(ctx.world.of_device(device_id) & soil_sensors) if device_id else []
        copied = [c.attributes.get("external_sensor") for e in own if (c := state(ctx, e)) is not None]
        readings = s.attributes.get("sensors")
        if isinstance(readings, dict):
            copied.append(readings.get("moisture"))
        sensors = [*own, *(e for e in copied if isinstance(e, str) and e in soil_sensors)]
        out.append(
            Plant(
                entity_id=entity_id,
                device_id=device_id,
                soil=next((e for e in sensors if ctx.world.value(e) is not None), None),
                sensors=frozenset(sensors),
                minimum=_minimum(ctx, device_id),
            )
        )
    return out


def _minimum(ctx: DetectionContext, device_id: str | None) -> float | None:
    if device_id is None:
        return None
    for entry in er.async_entries_for_device(er.async_get(ctx.hass), device_id):
        if entry.domain == "number" and (
            _MINIMUM.search(entry.translation_key or "") or _MINIMUM.search(entry.unique_id)
        ):
            return ctx.world.value(entry.entity_id)
    return None


def dry_level(ctx: DetectionContext, entity_id: str, minimum: float | None = None) -> float | None:
    """The soil moisture when it is below the plant's own limit, or below the setting when it has none."""
    value, info = ctx.world.value(entity_id), ctx.world.entity(entity_id)
    if value is None or info is None or info.domain != "sensor" or (info.unit and info.unit != "%"):
        return None
    limit = minimum if minimum is not None else float(setting(ctx, "detectors.watering.min", entity_id))
    return value if value < limit else None


def is_dry(ctx: DetectionContext, plant: Plant) -> bool:
    return (
        plant.soil is not None
        and bool(ctx.settings.get("detectors.watering.enabled"))
        and dry_level(ctx, plant.soil, plant.minimum) is not None
    )


def reports_only_dry_soil(s: State) -> bool:
    problems = s.attributes.get("problems")
    if isinstance(problems, list):
        found = {(str(p.get("sensor_type")), str(p.get("status")).lower()) for p in problems if isinstance(p, dict)}
    else:
        found = {tuple(p.split()) for p in str(s.attributes.get("problem") or "").split(",")} - {(), ("none",)}
    return found <= {("moisture", "low")}


def reported_problems(ctx: DetectionContext, s: State) -> list[dict[str, str]]:
    """What the plant complains about: `what`, `status` (low, high) and, when known, `value` and `limit`."""
    listed = s.attributes.get("problems")
    if isinstance(listed, list):
        found = [
            (p.get("sensor_type"), p.get("status"), p.get("current"), p.get("min"), p.get("max"))
            for p in listed
            if isinstance(p, dict)
        ]
    else:
        pairs = [p.rsplit(None, 1) for p in str(s.attributes.get("problem") or "").split(",")]
        found = [(p[0].strip(), p[1], s.attributes.get(p[0].strip()), None, None) for p in pairs if len(p) == 2]
    out = []
    for what, reported, value, low, high in found:
        status = str(reported).lower()
        if status not in ("low", "high"):
            continue
        degrees = ctx.hass.config.units.temperature_unit
        unit = _UNITS.get(str(what), f" {degrees}" if "temperature" in str(what) else "")
        item = {"what": str(what), "status": status}
        for key, number in (("value", value), ("limit", low if status == "low" else high)):
            try:
                item[key] = f"{float(number):g}{unit}"
            except TypeError, ValueError:
                continue
        out.append(item)
    return out


def covered_problem_sensors(ctx: DetectionContext, plants: list[Plant]) -> set[str]:
    """Problem sensors that only repeat what the plant or its watering already says."""
    problem_sensors = ctx.world.with_role(Role.PROBLEM)
    out: set[str] = set()
    owned: set[str] = set()
    for plant in plants:
        on_plant = ctx.world.of_device(plant.device_id) & problem_sensors if plant.device_id else set()
        s = state(ctx, plant.entity_id)
        reported = (s is not None and s.state == "problem") or is_dry(ctx, plant)
        out |= {e for e in on_plant if reported or _is_dry_flag(ctx, e)}
        owned |= plant.sensors
        for sensor in plant.sensors:
            out |= _dry_flags(ctx, sensor, problem_sensors)
    if ctx.settings.get("detectors.watering.enabled"):
        for sensor in ctx.world.with_role(Role.SOIL_MOISTURE) - owned:
            if dry_level(ctx, sensor) is not None:
                out |= _dry_flags(ctx, sensor, problem_sensors)
    return out


def _dry_flags(ctx: DetectionContext, sensor: str, problem_sensors: set[str]) -> set[str]:
    device_id = device_of(ctx, sensor)
    if device_id is None:
        return set()
    return {e for e in ctx.world.of_device(device_id) & problem_sensors if _is_dry_flag(ctx, e)}


def _is_dry_flag(ctx: DetectionContext, entity_id: str) -> bool:
    entry = er.async_get(ctx.hass).async_get(entity_id)
    names = [entity_id, *([entry.translation_key or "", entry.unique_id] if entry else [])]
    return any(_DRY_FLAG.search(n) for n in names)
