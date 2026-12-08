from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .add_prefix_list_entry import AddPrefixListEntry, AddPrefixListEntryDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateManagedPrefixListRequest(SdkBaseModel):
    action: Literal["CreateManagedPrefixList"] = Field(default="CreateManagedPrefixList", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    prefix_list_name: str = Field(alias="PrefixListName")
    """A name for the prefix list. Constraints: Up to 255 characters in length. The name cannot start with
    com.amazonaws."""

    entries: Optional[list[AddPrefixListEntry]] = Field(default=UNSET, alias="Entries")
    """One or more entries for the prefix list."""

    max_entries: int = Field(alias="MaxEntries")
    """The maximum number of entries for the prefix list."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the prefix list during creation."""

    address_family: str = Field(alias="AddressFamily")
    """The IP address type. Valid Values: IPv4 | IPv6"""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier you provide to ensure the idempotency of the request. For more information, see
    Ensuring idempotency. Constraints: Up to 255 UTF-8 characters in length."""


class ActionCreateManagedPrefixListRequestDict(TypedDict):
    action: Literal["CreateManagedPrefixList"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    prefix_list_name: str
    entries: NotRequired[list[AddPrefixListEntryDict]]
    max_entries: int
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    address_family: str
    client_token: NotRequired[str]
