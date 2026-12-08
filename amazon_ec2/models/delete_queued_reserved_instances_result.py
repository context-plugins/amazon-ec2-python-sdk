from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failed_queued_purchase_deletion import FailedQueuedPurchaseDeletion, FailedQueuedPurchaseDeletionDict
from .successful_queued_purchase_deletion import SuccessfulQueuedPurchaseDeletion, SuccessfulQueuedPurchaseDeletionDict


class DeleteQueuedReservedInstancesResult(SdkBaseModel):
    successful_queued_purchase_deletions: Optional[list[SuccessfulQueuedPurchaseDeletion]] = Field(
        default=UNSET, alias="SuccessfulQueuedPurchaseDeletions"
    )
    """Information about the queued purchases that were successfully deleted."""

    failed_queued_purchase_deletions: Optional[list[FailedQueuedPurchaseDeletion]] = Field(
        default=UNSET, alias="FailedQueuedPurchaseDeletions"
    )
    """Information about the queued purchases that could not be deleted."""


class DeleteQueuedReservedInstancesResultDict(TypedDict):
    successful_queued_purchase_deletions: NotRequired[list[SuccessfulQueuedPurchaseDeletionDict]]
    failed_queued_purchase_deletions: NotRequired[list[FailedQueuedPurchaseDeletionDict]]
