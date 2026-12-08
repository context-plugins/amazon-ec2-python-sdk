from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnableIpamOrganizationAdminAccountResult(SdkBaseModel):
    success: Optional[bool] = Field(default=UNSET, alias="Success")
    """The result of enabling the IPAM account."""


class EnableIpamOrganizationAdminAccountResultDict(TypedDict):
    success: NotRequired[bool]
