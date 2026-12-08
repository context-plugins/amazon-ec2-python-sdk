from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_enable_dns_support import AttributeEnableDnsSupportOrStr


class ActionDescribeVpcAttributeRequest(SdkBaseModel):
    action: Literal["DescribeVpcAttribute"] = Field(default="DescribeVpcAttribute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    attribute: AttributeEnableDnsSupportOrStr = Field(alias="Attribute")
    """The VPC attribute."""

    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeVpcAttributeRequestDict(TypedDict):
    action: Literal["DescribeVpcAttribute"]
    version: Literal["2016-11-15"]
    attribute: AttributeEnableDnsSupportOrStr
    vpc_id: str
    dry_run: NotRequired[bool]
