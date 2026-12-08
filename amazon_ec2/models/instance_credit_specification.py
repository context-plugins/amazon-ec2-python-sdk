from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceCreditSpecification(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    cpu_credits: Optional[str] = Field(default=UNSET, alias="CpuCredits")
    """The credit option for CPU usage of the instance. Valid values: standard | unlimited"""


class InstanceCreditSpecificationDict(TypedDict):
    instance_id: NotRequired[str]
    cpu_credits: NotRequired[str]
