from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_group_reference import SecurityGroupReference, SecurityGroupReferenceDict


class DescribeSecurityGroupReferencesResult(SdkBaseModel):
    security_group_reference_set: Optional[list[SecurityGroupReference]] = Field(
        default=UNSET, alias="SecurityGroupReferenceSet"
    )
    """Information about the VPCs with the referencing security groups."""


class DescribeSecurityGroupReferencesResultDict(TypedDict):
    security_group_reference_set: NotRequired[list[SecurityGroupReferenceDict]]
