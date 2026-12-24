"""Sensors: open situations (count and list), AI spend today and this month (with their budgets), next plan change."""

from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any

from homeassistant.components.sensor import SensorDeviceClass, SensorEntity, SensorStateClass
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.util import dt as dt_util

from .entity import HomeAIEntity

MAX_ENTITIES = 5


async def async_setup_entry(
    hass: HomeAssistant, entry: Any, async_add_entities: AddConfigEntryEntitiesCallback
) -> None:
    rt = entry.runtime_data
    entities: list[SensorEntity] = []
    if rt.module("situations") is not None:
        entities.append(SituationsSensor(rt))
    if rt.module("scheduler") is not None:
        entities.append(NextPlanSensor(rt))
    if rt.module("ai") is not None:
        entities += [AICostSensor(rt, "ai_cost_today"), AICostSensor(rt, "ai_cost_month")]
    from .platform_extras import extra_entities

    entities += extra_entities(rt, "sensor")
    async_add_entities(entities)


class SituationsSensor(HomeAIEntity, SensorEntity):
    """Number of open situations that need attention (severity ≥ 1, not acknowledged); attribute: the list."""

    platform_domain = "sensor"
    _unrecorded_attributes = frozenset({"situations"})

    def __init__(self, runtime: Any) -> None:
        super().__init__(runtime, "situations")

    async def async_added_to_hass(self) -> None:
        engine = self.rt.module("situations")
        self.async_on_remove(engine.listen(self._changed))
        self.async_on_remove(self.rt.on_tick(lambda _now: self.async_write_ha_state()))

    @callback
    def _changed(self, _event: str, _situation: Any) -> None:
        self.async_write_ha_state()

    @property
    def native_value(self) -> int:
        engine = self.rt.module("situations")
        return sum(1 for s in engine.open() if s.severity >= 1 and not s.muted())

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        engine = self.rt.module("situations")
        lang = self.rt.language
        return {
            "situations": [
                {
                    "id": s.id,
                    "kind": s.kind,
                    "title": s.title(lang),
                    "severity": s.severity,
                    "category": s.category,
                    "entities": s.entities[:MAX_ENTITIES],
                    "area_id": s.primary.area_id if s.primary else None,
                    "who": s.assessment.get("who"),
                    "phase": str(s.phase),
                    "since": (s.opened_at or s.first_seen).isoformat(timespec="seconds"),
                    "acknowledged": s.acked_at is not None,
                    "repairing": s.repair.get("status") in ("waiting", "trying"),
                }
                for s in engine.open()
            ]
        }


class AICostSensor(HomeAIEntity, SensorEntity):
    """Estimated AI spend today or this month (from known prices or the tiers' own prices)."""

    platform_domain = "sensor"
    _attr_device_class = SensorDeviceClass.MONETARY
    _attr_native_unit_of_measurement = "USD"
    _attr_suggested_display_precision = 2

    def __init__(self, runtime: Any, key: str) -> None:
        super().__init__(runtime, key)
        self._attr_state_class = SensorStateClass.TOTAL

    async def async_added_to_hass(self) -> None:
        self.async_on_remove(self.rt.module("ai").ledger.listen(self.async_write_ha_state))
        self.async_on_remove(self.rt.on_tick(lambda _now: self.async_write_ha_state()))
        self.async_on_remove(
            self.rt.settings.listen(
                "ai", lambda key: self.async_write_ha_state() if key.startswith("ai.budget") else None
            )
        )

    @property
    def native_value(self) -> float:
        ledger = self.rt.module("ai").ledger
        return round(ledger.today() if self.translation_key == "ai_cost_today" else ledger.month(), 4)

    @property
    def last_reset(self) -> datetime:
        """Start of the local day or month the total counts from (a `total` that starts over needs it; without
        it the recorder took the drop at midnight for negative spend)."""
        start = dt_util.start_of_local_day()
        return start.replace(day=1) if self.translation_key == "ai_cost_month" else start

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        ledger = self.rt.module("ai").ledger
        period = "daily" if self.translation_key == "ai_cost_today" else "monthly"
        limit = float(self.rt.settings.get(f"ai.budget_{period}"))
        return {
            "calls_today": ledger.calls_today(),
            "budget": limit or None,  # zero: no limit
            "budget_allowed": ledger.allowed(),
        }


class NextPlanSensor(HomeAIEntity, SensorEntity):
    """When the home's plan does something next; attributes say what."""

    platform_domain = "sensor"
    _attr_device_class = SensorDeviceClass.TIMESTAMP

    def __init__(self, runtime: Any) -> None:
        super().__init__(runtime, "next_plan_change")

    async def async_added_to_hass(self) -> None:
        self.async_on_remove(self.rt.module("scheduler").listen(self.async_write_ha_state))
        self.async_on_remove(self.rt.on_tick(lambda _now: self.async_write_ha_state()))

    def _next(self) -> tuple[Any, dict[str, Any]] | None:
        from homeassistant.util import dt as dt_util

        now = dt_util.utcnow()
        found = self.rt.module("scheduler").occurrences(now, now + timedelta(days=8))
        return found[0] if found else None

    @property
    def native_value(self) -> Any:
        found = self._next()
        return found[0] if found else None

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        found = self._next()
        if not found:
            return {}
        entry = found[1]
        return {"title": entry["title"], "entry_id": entry["id"], "reminder": bool(entry.get("reminder"))}
