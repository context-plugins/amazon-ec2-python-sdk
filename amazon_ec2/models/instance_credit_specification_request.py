from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceCreditSpecificationRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance."""

    cpu_credits: Optional[str] = Field(default=UNSET, alias="CpuCredits")
    """The credit option for CPU usage of the instance. Valid values: standard | unlimited T3 instances with host
    tenancy do not support the unlimited CPU credit option."""


class InstanceCreditSpecificationRequestDict(TypedDict):
    instance_id: str
    cpu_credits: NotRequired[str]
