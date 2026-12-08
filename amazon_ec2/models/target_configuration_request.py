from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TargetConfigurationRequest(SdkBaseModel):
    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of instances the Convertible Reserved Instance offering can be applied to. This parameter is reserved
    and cannot be specified in a request"""

    offering_id: str = Field(alias="OfferingId")
    """The Convertible Reserved Instance offering ID."""


class TargetConfigurationRequestDict(TypedDict):
    instance_count: NotRequired[int]
    offering_id: str
