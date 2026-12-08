from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_encryption_non_compliant_resource import (
    VpcEncryptionNonCompliantResource,
    VpcEncryptionNonCompliantResourceDict,
)


class GetVpcResourcesBlockingEncryptionEnforcementResult(SdkBaseModel):
    non_compliant_resources: Optional[list[VpcEncryptionNonCompliantResource]] = Field(
        default=UNSET, alias="NonCompliantResources"
    )
    """Information about resources that are blocking encryption enforcement."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class GetVpcResourcesBlockingEncryptionEnforcementResultDict(TypedDict):
    non_compliant_resources: NotRequired[list[VpcEncryptionNonCompliantResourceDict]]
    next_token: NotRequired[str]
