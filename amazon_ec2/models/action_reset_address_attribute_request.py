from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionResetAddressAttributeRequest(SdkBaseModel):
    action: Literal["ResetAddressAttribute"] = Field(default="ResetAddressAttribute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    allocation_id: str = Field(alias="AllocationId")
    """[EC2-VPC] The allocation ID."""

    attribute: Literal["domain-name"] = Field(default="domain-name", alias="Attribute")
    """The attribute of the IP address."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionResetAddressAttributeRequestDict(TypedDict):
    action: Literal["ResetAddressAttribute"]
    version: Literal["2016-11-15"]
    allocation_id: str
    attribute: Literal["domain-name"]
    dry_run: NotRequired[bool]
