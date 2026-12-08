from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .storage_location import StorageLocation, StorageLocationDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateFpgaImageRequest(SdkBaseModel):
    action: Literal["CreateFpgaImage"] = Field(default="CreateFpgaImage", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    input_storage_location: StorageLocation = Field(alias="InputStorageLocation")
    logs_storage_location: Optional[StorageLocation] = Field(default=UNSET, alias="LogsStorageLocation")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the AFI."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A name for the AFI."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring Idempotency."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the FPGA image during creation."""


class ActionCreateFpgaImageRequestDict(TypedDict):
    action: Literal["CreateFpgaImage"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    input_storage_location: StorageLocationDict
    logs_storage_location: NotRequired[StorageLocationDict]
    description: NotRequired[str]
    name: NotRequired[str]
    client_token: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
