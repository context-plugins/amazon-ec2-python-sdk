from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.address_transfer_status import AddressTransferStatusOrStr


class AddressTransfer(SdkBaseModel):
    public_ip: Optional[str] = Field(default=UNSET, alias="PublicIp")
    """The Elastic IP address being transferred."""

    allocation_id: Optional[str] = Field(default=UNSET, alias="AllocationId")
    """The allocation ID of an Elastic IP address."""

    transfer_account_id: Optional[str] = Field(default=UNSET, alias="TransferAccountId")
    """The ID of the account that you want to transfer the Elastic IP address to."""

    transfer_offer_expiration_timestamp: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="TransferOfferExpirationTimestamp"
    )
    """The timestamp when the Elastic IP address transfer expired. When the source account starts the transfer, the
    transfer account has seven hours to allocate the Elastic IP address to complete the transfer, or the Elastic IP
    address will return to its original owner."""

    transfer_offer_accepted_timestamp: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="TransferOfferAcceptedTimestamp"
    )
    """The timestamp when the Elastic IP address transfer was accepted."""

    address_transfer_status: Optional[AddressTransferStatusOrStr] = Field(default=UNSET, alias="AddressTransferStatus")
    """The Elastic IP address transfer status."""


class AddressTransferDict(TypedDict):
    public_ip: NotRequired[str]
    allocation_id: NotRequired[str]
    transfer_account_id: NotRequired[str]
    transfer_offer_expiration_timestamp: NotRequired[RFC3339DateTime]
    transfer_offer_accepted_timestamp: NotRequired[RFC3339DateTime]
    address_transfer_status: NotRequired[AddressTransferStatusOrStr]
