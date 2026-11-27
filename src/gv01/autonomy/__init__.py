"""Autonomy layer: mode manager, health monitor, mission supervisor, failsafe logic."""

from enum import StrEnum


class FlightMode(StrEnum):
    """Top-level flight modes exposed to the pilot and ground station."""

    MANUAL = "manual"
    AUTONOMOUS = "autonomous"


def can_engage_autonomy(*, link_ok: bool, nav_ok: bool, battery_ok: bool) -> bool:
    """Return True only when every pre-engagement health check passes.

    Mirrors the engagement conditions in spec section 4.1.3: a valid control
    link, a valid navigation solution and a valid battery state. Hydrogen status
    is added in Stage 4.
    """
    return link_ok and nav_ok and battery_ok
