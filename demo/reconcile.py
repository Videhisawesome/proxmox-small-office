"""Offline reference model. All inputs are local synthetic fixtures."""
from dataclasses import dataclass
from typing import Mapping


@dataclass(frozen=True)
class BindingPlan:
    detach: dict[str, str]
    attach: dict[str, str]


def plan_bindings(
    current: Mapping[str, str], desired: Mapping[str, str]
) -> BindingPlan:
    """Inputs contain only managed devices; desired is a complete validated snapshot."""
    if len(set(desired.values())) != len(desired):
        raise ValueError("one active address cannot belong to two devices")
    return BindingPlan(
        detach={device: ip for device, ip in current.items() if desired.get(device) != ip},
        attach={device: ip for device, ip in desired.items() if current.get(device) != ip},
    )


def enrich_ap(
    inventory: Mapping[str, dict], sightings: Mapping[str, tuple[str, str]]
) -> dict[str, dict]:
    """Sightings are positive Wi-Fi observations, not presence verdicts."""
    result = {device: dict(row) for device, row in inventory.items()}
    for device, (ap, band) in sightings.items():
        if device in result:
            result[device].update(ap=ap, band=band)
    return result
