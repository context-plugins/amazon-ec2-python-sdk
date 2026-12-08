from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_prefix_list_resolver_target import IpamPrefixListResolverTarget, IpamPrefixListResolverTargetDict


class CreateIpamPrefixListResolverTargetResult(SdkBaseModel):
    ipam_prefix_list_resolver_target: Optional[IpamPrefixListResolverTarget] = Field(
        default=UNSET, alias="IpamPrefixListResolverTarget"
    )


class CreateIpamPrefixListResolverTargetResultDict(TypedDict):
    ipam_prefix_list_resolver_target: NotRequired[IpamPrefixListResolverTargetDict]
