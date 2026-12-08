from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ImportKeyPairRequest(SdkBaseModel):
    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the imported key pair."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    key_name: str = Field(alias="KeyName")
    """A unique name for the key pair."""

    public_key_material: str = Field(alias="PublicKeyMaterial")
    """The public key."""


class ImportKeyPairRequestDict(TypedDict):
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
    key_name: str
    public_key_material: str
