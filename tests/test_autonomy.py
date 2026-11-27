from gv01.autonomy import FlightMode, can_engage_autonomy


def test_flight_modes_are_distinct() -> None:
    assert FlightMode.MANUAL != FlightMode.AUTONOMOUS


def test_autonomy_requires_all_health_checks() -> None:
    assert can_engage_autonomy(link_ok=True, nav_ok=True, battery_ok=True)
    assert not can_engage_autonomy(link_ok=False, nav_ok=True, battery_ok=True)
    assert not can_engage_autonomy(link_ok=True, nav_ok=False, battery_ok=True)
    assert not can_engage_autonomy(link_ok=True, nav_ok=True, battery_ok=False)
