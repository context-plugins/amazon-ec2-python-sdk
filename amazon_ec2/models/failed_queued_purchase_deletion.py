from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delete_queued_reserved_instances_error import (
    DeleteQueuedReservedInstancesError,
    DeleteQueuedReservedInstancesErrorDict,
)


class FailedQueuedPurchaseDeletion(SdkBaseModel):
    error: Optional[DeleteQueuedReservedInstancesError] = Field(default=UNSET, alias="Error")
    reserved_instances_id: Optional[str] = Field(default=UNSET, alias="ReservedInstancesId")
    """The ID of the Reserved Instance."""


class FailedQueuedPurchaseDeletionDict(TypedDict):
    error: NotRequired[DeleteQueuedReservedInstancesErrorDict]
    reserved_instances_id: NotRequired[str]
