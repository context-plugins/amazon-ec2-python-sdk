from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDisassociateAddressRequest(SdkBaseModel):
    action: Literal["DisassociateAddress"] = Field(default="DisassociateAddress", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    association_id: Optional[str] = Field(default=UNSET, alias="AssociationId")
    """The association ID. This parameter is required."""

    public_ip: Optional[str] = Field(default=UNSET, alias="PublicIp")
    """Deprecated."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDisassociateAddressRequestDict(TypedDict):
    action: Literal["DisassociateAddress"]
    version: Literal["2016-11-15"]
    association_id: NotRequired[str]
    public_ip: NotRequired[str]
    dry_run: NotRequired[bool]
