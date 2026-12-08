from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateCoipCidrRequest(SdkBaseModel):
    cidr: str = Field(alias="Cidr")
    """A customer-owned IP address range to create."""

    coip_pool_id: str = Field(alias="CoipPoolId")
    """The ID of the address pool."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class CreateCoipCidrRequestDict(TypedDict):
    cidr: str
    coip_pool_id: str
    dry_run: NotRequired[bool]
