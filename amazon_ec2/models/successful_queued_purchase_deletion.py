from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SuccessfulQueuedPurchaseDeletion(SdkBaseModel):
    reserved_instances_id: Optional[str] = Field(default=UNSET, alias="ReservedInstancesId")
    """The ID of the Reserved Instance."""


class SuccessfulQueuedPurchaseDeletionDict(TypedDict):
    reserved_instances_id: NotRequired[str]
