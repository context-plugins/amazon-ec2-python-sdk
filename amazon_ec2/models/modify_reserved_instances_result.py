from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyReservedInstancesResult(SdkBaseModel):
    reserved_instances_modification_id: Optional[str] = Field(default=UNSET, alias="ReservedInstancesModificationId")
    """The ID for the modification."""


class ModifyReservedInstancesResultDict(TypedDict):
    reserved_instances_modification_id: NotRequired[str]
