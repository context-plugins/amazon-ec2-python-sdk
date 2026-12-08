from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CapacityReservationPreferenceAmazonElasticComputeCloudLaunchTemplateVersionApi(str, Enum):
    """Indicates the instance's Capacity Reservation preferences. Possible preferences include:
    capacity-reservations-only - The instance will only run in a Capacity Reservation or Capacity Reservation group. If
    capacity isn't available, the instance will fail to launch. open - The instance can run in any open Capacity
    Reservation that has matching attributes (instance type, platform, Availability Zone, tenancy). none - The instance
    avoids running in a Capacity Reservation even if one is available. The instance runs in On-Demand capacity."""

    CAPACITY_RESERVATIONS_ONLY = "capacity-reservations-only"
    OPEN = "open"
    NONE = "none"

    __str__ = str.__str__


CapacityReservationPreferenceAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr: TypeAlias = Annotated[
    CapacityReservationPreferenceAmazonElasticComputeCloudLaunchTemplateVersionApi | str,
    open_enum_validator(CapacityReservationPreferenceAmazonElasticComputeCloudLaunchTemplateVersionApi),
]
