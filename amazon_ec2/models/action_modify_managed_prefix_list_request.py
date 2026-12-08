from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .add_prefix_list_entry import AddPrefixListEntry, AddPrefixListEntryDict
from .remove_prefix_list_entry import RemovePrefixListEntry, RemovePrefixListEntryDict


class ActionModifyManagedPrefixListRequest(SdkBaseModel):
    action: Literal["ModifyManagedPrefixList"] = Field(default="ModifyManagedPrefixList", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    prefix_list_id: str = Field(alias="PrefixListId")
    """The ID of the prefix list."""

    current_version: Optional[int] = Field(default=UNSET, alias="CurrentVersion")
    """The current version of the prefix list."""

    prefix_list_name: Optional[str] = Field(default=UNSET, alias="PrefixListName")
    """A name for the prefix list."""

    add_entries: Optional[list[AddPrefixListEntry]] = Field(default=UNSET, alias="AddEntries")
    """One or more entries to add to the prefix list."""

    remove_entries: Optional[list[RemovePrefixListEntry]] = Field(default=UNSET, alias="RemoveEntries")
    """One or more entries to remove from the prefix list."""

    max_entries: Optional[int] = Field(default=UNSET, alias="MaxEntries")
    """The maximum number of entries for the prefix list. You cannot modify the entries of a prefix list and modify the
    size of a prefix list at the same time. If any of the resources that reference the prefix list cannot support the
    new maximum size, the modify operation fails. Check the state message for the IDs of the first ten resources that do
    not support the new maximum size."""

    ipam_prefix_list_resolver_sync_enabled: Optional[bool] = Field(
        default=UNSET, alias="IpamPrefixListResolverSyncEnabled"
    )
    """Indicates whether synchronization with an IPAM prefix list resolver should be enabled for this managed prefix
    list. When enabled, the prefix list CIDRs are automatically updated based on the associated resolver's CIDR
    selection rules."""


class ActionModifyManagedPrefixListRequestDict(TypedDict):
    action: Literal["ModifyManagedPrefixList"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    prefix_list_id: str
    current_version: NotRequired[int]
    prefix_list_name: NotRequired[str]
    add_entries: NotRequired[list[AddPrefixListEntryDict]]
    remove_entries: NotRequired[list[RemovePrefixListEntryDict]]
    max_entries: NotRequired[int]
    ipam_prefix_list_resolver_sync_enabled: NotRequired[bool]
