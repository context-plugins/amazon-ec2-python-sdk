from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteCoipCidrRequest(SdkBaseModel):
    action: Literal["DeleteCoipCidr"] = Field(default="DeleteCoipCidr", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    cidr: str = Field(alias="Cidr")
    """A customer-owned IP address range that you want to delete."""

    coip_pool_id: str = Field(alias="CoipPoolId")
    """The ID of the customer-owned address pool."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteCoipCidrRequestDict(TypedDict):
    action: Literal["DeleteCoipCidr"]
    version: Literal["2016-11-15"]
    cidr: str
    coip_pool_id: str
    dry_run: NotRequired[bool]
