from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_classic_link import VpcClassicLink, VpcClassicLinkDict


class DescribeVpcClassicLinkResult(SdkBaseModel):
    vpcs: Optional[list[VpcClassicLink]] = Field(default=UNSET, alias="Vpcs")
    """The ClassicLink status of the VPCs."""


class DescribeVpcClassicLinkResultDict(TypedDict):
    vpcs: NotRequired[list[VpcClassicLinkDict]]
