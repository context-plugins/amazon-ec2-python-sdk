from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class CreateVpcEncryptionControlRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC for which to create the encryption control configuration."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the VPC Encryption Control resource."""


class CreateVpcEncryptionControlRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    vpc_id: str
    tag_specifications: NotRequired[list[TagSpecificationDict]]
