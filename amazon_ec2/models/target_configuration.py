from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TargetConfiguration(SdkBaseModel):
    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of instances the Convertible Reserved Instance offering can be applied to. This parameter is reserved
    and cannot be specified in a request"""

    offering_id: Optional[str] = Field(default=UNSET, alias="OfferingId")
    """The ID of the Convertible Reserved Instance offering."""


class TargetConfigurationDict(TypedDict):
    instance_count: NotRequired[int]
    offering_id: NotRequired[str]
