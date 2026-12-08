from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.lifecycle import LifecycleOrStr
from .launch_template_and_overrides_response import (
    LaunchTemplateAndOverridesResponse,
    LaunchTemplateAndOverridesResponseDict,
)


class DescribeFleetError(SdkBaseModel):
    launch_template_and_overrides: Optional[LaunchTemplateAndOverridesResponse] = Field(
        default=UNSET, alias="LaunchTemplateAndOverrides"
    )
    lifecycle: Optional[LifecycleOrStr] = Field(default=UNSET, alias="Lifecycle")
    """Indicates if the instance that could not be launched was a Spot, On-Demand, Capacity Block for ML, or
    interruptible Capacity Reservation instance. If you are using ReservedCapacityOptions with
    on-demand-capacity-reservation in the ReservationTypes list, the value can also be
    on-demand-capacity-reservation."""

    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """The error code that indicates why the instance could not be launched. For more information about error codes, see
    Error codes."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """The error message that describes why the instance could not be launched. For more information about error
    messages, see Error codes."""


class DescribeFleetErrorDict(TypedDict):
    launch_template_and_overrides: NotRequired[LaunchTemplateAndOverridesResponseDict]
    lifecycle: NotRequired[LifecycleOrStr]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
