from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisableIpamOrganizationAdminAccountResult(SdkBaseModel):
    success: Optional[bool] = Field(default=UNSET, alias="Success")
    """The result of disabling the IPAM account."""


class DisableIpamOrganizationAdminAccountResultDict(TypedDict):
    success: NotRequired[bool]
