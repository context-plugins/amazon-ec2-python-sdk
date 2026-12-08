from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnableAddressTransferRequest(SdkBaseModel):
    allocation_id: str = Field(alias="AllocationId")
    """The allocation ID of an Elastic IP address."""

    transfer_account_id: str = Field(alias="TransferAccountId")
    """The ID of the account that you want to transfer the Elastic IP address to."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class EnableAddressTransferRequestDict(TypedDict):
    allocation_id: str
    transfer_account_id: str
    dry_run: NotRequired[bool]
