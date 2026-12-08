from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ImportKeyPairResult(SdkBaseModel):
    key_fingerprint: Optional[str] = Field(default=UNSET, alias="KeyFingerprint")
    """For RSA key pairs, the key fingerprint is the MD5 public key fingerprint as specified in section 4 of RFC 4716.
    For ED25519 key pairs, the key fingerprint is the base64-encoded SHA-256 digest, which is the default for OpenSSH,
    starting with OpenSSH 6.8."""

    key_name: Optional[str] = Field(default=UNSET, alias="KeyName")
    """The key pair name that you provided."""

    key_pair_id: Optional[str] = Field(default=UNSET, alias="KeyPairId")
    """The ID of the resulting key pair."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags applied to the imported key pair."""


class ImportKeyPairResultDict(TypedDict):
    key_fingerprint: NotRequired[str]
    key_name: NotRequired[str]
    key_pair_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
