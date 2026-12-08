from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RunScheduledInstancesResult(SdkBaseModel):
    instance_id_set: Optional[list[str]] = Field(default=UNSET, alias="InstanceIdSet")
    """The IDs of the newly launched instances."""


class RunScheduledInstancesResultDict(TypedDict):
    instance_id_set: NotRequired[list[str]]
