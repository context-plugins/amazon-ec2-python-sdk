from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_block_public_access_exclusion import VpcBlockPublicAccessExclusion, VpcBlockPublicAccessExclusionDict


class DeleteVpcBlockPublicAccessExclusionResult(SdkBaseModel):
    vpc_block_public_access_exclusion: Optional[VpcBlockPublicAccessExclusion] = Field(
        default=UNSET, alias="VpcBlockPublicAccessExclusion"
    )


class DeleteVpcBlockPublicAccessExclusionResultDict(TypedDict):
    vpc_block_public_access_exclusion: NotRequired[VpcBlockPublicAccessExclusionDict]
