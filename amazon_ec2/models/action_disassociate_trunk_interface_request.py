from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDisassociateTrunkInterfaceRequest(SdkBaseModel):
    action: Literal["DisassociateTrunkInterface"] = Field(default="DisassociateTrunkInterface", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    association_id: str = Field(alias="AssociationId")
    """The ID of the association"""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDisassociateTrunkInterfaceRequestDict(TypedDict):
    action: Literal["DisassociateTrunkInterface"]
    version: Literal["2016-11-15"]
    association_id: str
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
