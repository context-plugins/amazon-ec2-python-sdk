from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_family import InstanceFamilyOrStr


class ActionGetDefaultCreditSpecificationRequest(SdkBaseModel):
    action: Literal["GetDefaultCreditSpecification"] = Field(default="GetDefaultCreditSpecification", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_family: InstanceFamilyOrStr = Field(alias="InstanceFamily")
    """The instance family."""


class ActionGetDefaultCreditSpecificationRequestDict(TypedDict):
    action: Literal["GetDefaultCreditSpecification"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    instance_family: InstanceFamilyOrStr
