from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyVpcTenancyRequest(SdkBaseModel):
    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC."""

    instance_tenancy: Literal["default"] = Field(default="default", alias="InstanceTenancy")
    """The instance tenancy attribute for the VPC."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ModifyVpcTenancyRequestDict(TypedDict):
    vpc_id: str
    instance_tenancy: Literal["default"]
    dry_run: NotRequired[bool]
