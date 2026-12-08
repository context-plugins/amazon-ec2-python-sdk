from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetachClassicLinkVpcRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance to unlink from the VPC."""

    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC to which the instance is linked."""


class DetachClassicLinkVpcRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    instance_id: str
    vpc_id: str
