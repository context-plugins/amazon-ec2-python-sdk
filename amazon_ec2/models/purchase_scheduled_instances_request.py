from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .purchase_request import PurchaseRequest, PurchaseRequestDict


class PurchaseScheduledInstancesRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that ensures the idempotency of the request. For more information, see Ensuring
    Idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    purchase_requests: list[PurchaseRequest] = Field(alias="PurchaseRequests")
    """The purchase requests."""


class PurchaseScheduledInstancesRequestDict(TypedDict):
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
    purchase_requests: list[PurchaseRequestDict]
