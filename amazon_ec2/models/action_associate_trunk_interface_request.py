from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAssociateTrunkInterfaceRequest(SdkBaseModel):
    action: Literal["AssociateTrunkInterface"] = Field(default="AssociateTrunkInterface", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    branch_interface_id: str = Field(alias="BranchInterfaceId")
    """The ID of the branch network interface."""

    trunk_interface_id: str = Field(alias="TrunkInterfaceId")
    """The ID of the trunk network interface."""

    vlan_id: Optional[int] = Field(default=UNSET, alias="VlanId")
    """The ID of the VLAN. This applies to the VLAN protocol."""

    gre_key: Optional[int] = Field(default=UNSET, alias="GreKey")
    """The application key. This applies to the GRE protocol."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionAssociateTrunkInterfaceRequestDict(TypedDict):
    action: Literal["AssociateTrunkInterface"]
    version: Literal["2016-11-15"]
    branch_interface_id: str
    trunk_interface_id: str
    vlan_id: NotRequired[int]
    gre_key: NotRequired[int]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
