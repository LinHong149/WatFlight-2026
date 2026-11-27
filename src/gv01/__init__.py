"""WATFlight GV-01 software packages.

Subpackages follow the Software Subteam architecture in the GV-01 design spec:
``autonomy`` (mission supervision, mode management, failsafes), ``sim`` (SITL
vehicle models and scenarios) and ``ground`` (telemetry display, logging, WISA
control bridge). Autopilot parameter files live in ``params/`` at the repo root.
"""

__version__ = "0.1.0"
