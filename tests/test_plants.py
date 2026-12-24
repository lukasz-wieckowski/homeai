"""Plants: one matter per plant, by the plant's own limit."""

from __future__ import annotations

from typing import Any

from homeassistant.core import HomeAssistant

from .common import settle, setup_homeai
from .home import Home, standard_home

LOW = {"sensor_type": "moisture", "status": "Low"}
HOT = {"sensor_type": "temperature", "status": "High"}
SOIL = {"unit_of_measurement": "%"}


def plant(home: Home, key: str, level: str, minimum: str | None, problems: list[dict[str, Any]], flag: str) -> None:
    probe = home.device(f"Probe {key}", area="Living room")
    home.entity(f"sensor.probe_{key}", level, device=probe, device_class="moisture", attrs=SOIL)
    home.entity(
        f"binary_sensor.probe_{key}", flag, device=probe, device_class="problem", unique_id=f"0x{key}_dry_zigbee2mqtt"
    )
    pot = home.device(key.title(), area="Living room")
    home.entity(
        f"plant.{key}",
        "problem" if problems else "ok",
        device=pot,
        attrs={"friendly_name": key.title(), "problems": problems},
    )
    home.entity(
        f"sensor.{key}_soil_moisture",
        level,
        device=pot,
        device_class="moisture",
        attrs={**SOIL, "external_sensor": f"sensor.probe_{key}"},
    )
    home.entity(f"binary_sensor.{key}_dry_soil", flag, device=pot, device_class="problem")
    if minimum is not None:
        home.entity(f"number.{key}_min", minimum, device=pot, unique_id=f"{key}-min-moisture")


async def situations(hass: HomeAssistant, rt: Any) -> list[tuple[str, tuple[str, ...]]]:
    await settle(hass, rt)
    return sorted(
        (signal.kind, signal.entities) for s in rt.module("situations").open() for signal in s.signals.values()
    )


async def test_a_dry_plant_is_one_matter(hass: HomeAssistant) -> None:
    home = standard_home(hass)
    plant(home, "fern", "25", "30", [LOW], "on")
    rt = await setup_homeai(hass)
    assert await situations(hass, rt) == [("plant_dry", ("plant.fern", "sensor.fern_soil_moisture"))]
    [s] = rt.module("situations").open()
    assert s.title("en") == "Water the plant: Fern"


async def test_the_plants_own_minimum_decides(hass: HomeAssistant) -> None:
    home = standard_home(hass)
    plant(home, "cactus", "12", "5", [], "on")
    plant(home, "ivy", "12", None, [LOW], "on")
    rt = await setup_homeai(hass)
    assert await situations(hass, rt) == [("plant_dry", ("plant.ivy", "sensor.ivy_soil_moisture"))]


async def test_a_dry_plant_with_another_problem_reports_both(hass: HomeAssistant) -> None:
    home = standard_home(hass)
    plant(home, "fern", "12", "30", [LOW, HOT], "on")
    rt = await setup_homeai(hass)
    assert [kind for kind, _ in await situations(hass, rt)] == ["plant_dry", "plant_problem"]


async def test_without_watering_the_plant_reports_dry_soil(hass: HomeAssistant) -> None:
    home = standard_home(hass)
    plant(home, "fern", "12", "30", [LOW], "on")
    rt = await setup_homeai(hass, {"detectors.watering.enabled": False})
    assert await situations(hass, rt) == [("plant_problem", ("plant.fern",))]


async def test_core_plant_reads_the_probe_directly(hass: HomeAssistant) -> None:
    home = standard_home(hass)
    probe = home.device("Probe", area="Living room")
    home.entity("sensor.probe", "10", device=probe, device_class="moisture", attrs=SOIL)
    home.entity("binary_sensor.probe_dry", "on", device=probe, device_class="problem")
    home.entity("binary_sensor.probe_fault", "on", device=probe, device_class="problem")
    attrs = {"friendly_name": "Fern", "problem": "moisture low", "sensors": {"moisture": "sensor.probe"}}
    hass.states.async_set("plant.fern", "problem", attrs)
    rt = await setup_homeai(hass)
    assert await situations(hass, rt) == [
        ("plant_dry", ("plant.fern", "sensor.probe")),
        ("problem_entity", ("binary_sensor.probe_fault",)),
    ]
    hass.states.async_set("plant.fern", "problem", {**attrs, "problem": "moisture low, temperature high"})
    assert [kind for kind, _ in await situations(hass, rt)] == ["plant_dry", "plant_problem", "problem_entity"]


async def test_a_probe_without_a_plant(hass: HomeAssistant) -> None:
    home = standard_home(hass)
    probe = home.device("Probe", area="Living room")
    home.entity("sensor.probe", "10", device=probe, device_class="moisture", attrs=SOIL)
    home.entity("binary_sensor.probe_dry", "on", device=probe, device_class="problem")
    rt = await setup_homeai(hass)
    assert await situations(hass, rt) == [("plant_dry", ("sensor.probe",))]
    home.set("sensor.probe", "30")
    assert await situations(hass, rt) == [("problem_entity", ("binary_sensor.probe_dry",))]


WET = {"sensor_type": "moisture", "status": "High", "current": "61.0", "min": "20.0", "max": "60.0"}


async def test_a_plant_says_what_is_wrong(hass: HomeAssistant) -> None:
    home = standard_home(hass)
    plant(home, "fern", "61", "20", [WET], "off")
    rt = await setup_homeai(hass)
    await settle(hass, rt)
    [s] = rt.module("situations").open()
    assert s.description("en") == "Soil moisture 61% (max. 60%) · Living room"
    assert s.description("pl") == "Wilgotność gleby 61% (maks. 60%) · Living room"
    plant(home, "ivy", "70", "20", [{**WET, "current": "70"}, {**HOT, "current": None}], "off")
    await settle(hass, rt)
    [s] = rt.module("situations").open()
    assert s.title("en") == "2 plants need attention"
    assert s.description("en") == (
        "Fern: soil moisture 61% (max. 60%); Ivy: soil moisture 70% (max. 60%), temperature (too high)"
    )


async def test_core_plant_says_what_is_wrong(hass: HomeAssistant) -> None:
    standard_home(hass)
    attrs = {"friendly_name": "Fern", "problem": "conductivity low, brightness high", "conductivity": 120}
    hass.states.async_set("plant.fern", "problem", attrs)
    rt = await setup_homeai(hass)
    await settle(hass, rt)
    [s] = rt.module("situations").open()
    assert s.description("en") == "Soil fertility 120 µS/cm (too low), light (too high)"
    hass.states.async_set("plant.fern", "problem", {"friendly_name": "Fern"})
    await settle(hass, rt)
    assert s.description("en") == ""
