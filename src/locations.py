"""California locations available in the dashboard.

Add new cities here to expand coverage without touching the rest of the app.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Location:
    name: str
    latitude: float
    longitude: float
    timezone: str = "America/Los_Angeles"


CALIFORNIA_LOCATIONS: dict[str, Location] = {
    loc.name: loc
    for loc in [
        Location("Los Angeles", 34.0522, -118.2437),
        Location("San Francisco", 37.7749, -122.4194),
        Location("San Diego", 32.7157, -117.1611),
        Location("Sacramento", 38.5816, -121.4944),
        Location("San Jose", 37.3382, -121.8863),
        Location("Fresno", 36.7378, -119.7871),
        Location("Oakland", 37.8044, -122.2712),
        Location("Long Beach", 33.7701, -118.1937),
        Location("Bakersfield", 35.3733, -119.0187),
        Location("Santa Barbara", 34.4208, -119.6982),
        Location("Palm Springs", 33.8303, -116.5453),
        Location("Lake Tahoe", 39.0968, -120.0324),
    ]
}
