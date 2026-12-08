from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_restore_address_to_classic_result import StatusRestoreAddressToClassicResultOrStr


class RestoreAddressToClassicResult(SdkBaseModel):
    public_ip: Optional[str] = Field(default=UNSET, alias="PublicIp")
    """The Elastic IP address."""

    status: Optional[StatusRestoreAddressToClassicResultOrStr] = Field(default=UNSET, alias="Status")
    """The move status for the IP address."""


class RestoreAddressToClassicResultDict(TypedDict):
    public_ip: NotRequired[str]
    status: NotRequired[StatusRestoreAddressToClassicResultOrStr]
