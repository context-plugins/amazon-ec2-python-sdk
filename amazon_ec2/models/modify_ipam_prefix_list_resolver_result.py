from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_prefix_list_resolver import IpamPrefixListResolver, IpamPrefixListResolverDict


class ModifyIpamPrefixListResolverResult(SdkBaseModel):
    ipam_prefix_list_resolver: Optional[IpamPrefixListResolver] = Field(default=UNSET, alias="IpamPrefixListResolver")


class ModifyIpamPrefixListResolverResultDict(TypedDict):
    ipam_prefix_list_resolver: NotRequired[IpamPrefixListResolverDict]
