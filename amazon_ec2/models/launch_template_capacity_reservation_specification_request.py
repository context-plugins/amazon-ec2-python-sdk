from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_target import CapacityReservationTarget, CapacityReservationTargetDict
from .enums.capacity_reservation_preference_amazon_elastic_compute_cloud_launch_template_version_api import (
    CapacityReservationPreferenceAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr,
)


class LaunchTemplateCapacityReservationSpecificationRequest(SdkBaseModel):
    capacity_reservation_preference: Optional[
        CapacityReservationPreferenceAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr
    ] = Field(default=UNSET, alias="CapacityReservationPreference")
    """Indicates the instance's Capacity Reservation preferences. Possible preferences include:
    capacity-reservations-only - The instance will only run in a Capacity Reservation or Capacity Reservation group. If
    capacity isn't available, the instance will fail to launch. open - The instance can run in any open Capacity
    Reservation that has matching attributes (instance type, platform, Availability Zone, tenancy). none - The instance
    avoids running in a Capacity Reservation even if one is available. The instance runs in On-Demand capacity."""

    capacity_reservation_target: Optional[CapacityReservationTarget] = Field(
        default=UNSET, alias="CapacityReservationTarget"
    )


class LaunchTemplateCapacityReservationSpecificationRequestDict(TypedDict):
    capacity_reservation_preference: NotRequired[
        CapacityReservationPreferenceAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr
    ]
    capacity_reservation_target: NotRequired[CapacityReservationTargetDict]
