from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class KeyPair(SdkBaseModel):
    key_pair_id: Optional[str] = Field(default=UNSET, alias="KeyPairId")
    """The ID of the key pair."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags applied to the key pair."""

    key_name: Optional[str] = Field(default=UNSET, alias="KeyName")
    """The name of the key pair."""

    key_fingerprint: Optional[str] = Field(default=UNSET, alias="KeyFingerprint")
    """For RSA key pairs, the key fingerprint is the SHA-1 digest of the DER encoded private key. For ED25519 key pairs,
    the key fingerprint is the base64-encoded SHA-256 digest, which is the default for OpenSSH, starting with OpenSSH
    6.8."""

    key_material: Optional[str] = Field(default=UNSET, alias="KeyMaterial")
    """An unencrypted PEM encoded RSA or ED25519 private key."""


class KeyPairDict(TypedDict):
    key_pair_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    key_name: NotRequired[str]
    key_fingerprint: NotRequired[str]
    key_material: NotRequired[str]
