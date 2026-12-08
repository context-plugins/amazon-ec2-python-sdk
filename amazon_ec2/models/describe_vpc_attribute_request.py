from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_enable_dns_support import AttributeEnableDnsSupportOrStr


class DescribeVpcAttributeRequest(SdkBaseModel):
    attribute: AttributeEnableDnsSupportOrStr = Field(alias="Attribute")
    """The VPC attribute."""

    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DescribeVpcAttributeRequestDict(TypedDict):
    attribute: AttributeEnableDnsSupportOrStr
    vpc_id: str
    dry_run: NotRequired[bool]
