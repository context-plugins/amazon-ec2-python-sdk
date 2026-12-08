from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format import FormatOrStr


class DiskImageDescription(SdkBaseModel):
    checksum: Optional[str] = Field(default=UNSET, alias="Checksum")
    """The checksum computed for the disk image."""

    format: Optional[FormatOrStr] = Field(default=UNSET, alias="Format")
    """The disk image format."""

    import_manifest_url: Optional[str] = Field(default=UNSET, alias="ImportManifestUrl")
    """A presigned URL for the import manifest stored in Amazon S3. For information about creating a presigned URL for
    an Amazon S3 object, read the "Query String Request Authentication Alternative" section of the Authenticating REST
    Requests topic in the Amazon Simple Storage Service Developer Guide. For information about the import manifest
    referenced by this API action, see VM Import Manifest."""

    size: Optional[int] = Field(default=UNSET, alias="Size")
    """The size of the disk image, in GiB."""


class DiskImageDescriptionDict(TypedDict):
    checksum: NotRequired[str]
    format: NotRequired[FormatOrStr]
    import_manifest_url: NotRequired[str]
    size: NotRequired[int]
