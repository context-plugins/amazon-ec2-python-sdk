from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeKeyPairsRequest(SdkBaseModel):
    action: Literal["DescribeKeyPairs"] = Field(default="DescribeKeyPairs", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    key_names: Optional[list[str]] = Field(default=UNSET, alias="KeyNames")
    """The key pair names. Default: Describes all of your key pairs."""

    key_pair_ids: Optional[list[str]] = Field(default=UNSET, alias="KeyPairIds")
    """The IDs of the key pairs."""

    include_public_key: Optional[bool] = Field(default=UNSET, alias="IncludePublicKey")
    """If true, the public key material is included in the response. Default: false"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. key-pair-id - The ID of the key pair. fingerprint - The fingerprint of the key pair. key-name - The
    name of the key pair. tag-key - The key of a tag assigned to the resource. Use this filter to find all resources
    assigned a tag with a specific key, regardless of the tag value. tag: - The key/value combination of a tag assigned
    to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all
    resources that have a tag with the key Owner and the value TeamA, specify tag:Owner for the filter name and TeamA
    for the filter value."""


class ActionDescribeKeyPairsRequestDict(TypedDict):
    action: Literal["DescribeKeyPairs"]
    version: Literal["2016-11-15"]
    key_names: NotRequired[list[str]]
    key_pair_ids: NotRequired[list[str]]
    include_public_key: NotRequired[bool]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
