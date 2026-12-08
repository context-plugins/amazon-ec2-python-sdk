from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.format import FormatOrStr


class DiskImageDetail(SdkBaseModel):
    format: FormatOrStr = Field(alias="Format")
    """The disk image format."""

    bytes_: int = Field(alias="Bytes")
    """The size of the disk image, in GiB."""

    import_manifest_url: str = Field(alias="ImportManifestUrl")
    """A presigned URL for the import manifest stored in Amazon S3 and presented here as an Amazon S3 presigned URL. For
    information about creating a presigned URL for an Amazon S3 object, read the "Query String Request Authentication
    Alternative" section of the Authenticating REST Requests topic in the Amazon Simple Storage Service Developer Guide.
    For information about the import manifest referenced by this API action, see VM Import Manifest."""


class DiskImageDetailDict(TypedDict):
    format: FormatOrStr
    bytes_: int
    import_manifest_url: str
