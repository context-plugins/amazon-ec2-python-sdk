from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_block_public_access_options import VpcBlockPublicAccessOptions, VpcBlockPublicAccessOptionsDict


class DescribeVpcBlockPublicAccessOptionsResult(SdkBaseModel):
    vpc_block_public_access_options: Optional[VpcBlockPublicAccessOptions] = Field(
        default=UNSET, alias="VpcBlockPublicAccessOptions"
    )


class DescribeVpcBlockPublicAccessOptionsResultDict(TypedDict):
    vpc_block_public_access_options: NotRequired[VpcBlockPublicAccessOptionsDict]
