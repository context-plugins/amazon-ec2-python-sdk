from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_family import InstanceFamilyOrStr


class GetDefaultCreditSpecificationRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_family: InstanceFamilyOrStr = Field(alias="InstanceFamily")
    """The instance family."""


class GetDefaultCreditSpecificationRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    instance_family: InstanceFamilyOrStr
