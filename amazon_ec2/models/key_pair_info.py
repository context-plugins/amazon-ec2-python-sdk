from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.key_type_key_pair_info import KeyTypeKeyPairInfoOrStr
from .tag_model import TagModel, TagModelDict


class KeyPairInfo(SdkBaseModel):
    key_pair_id: Optional[str] = Field(default=UNSET, alias="KeyPairId")
    """The ID of the key pair."""

    key_type: Optional[KeyTypeKeyPairInfoOrStr] = Field(default=UNSET, alias="KeyType")
    """The type of key pair."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags applied to the key pair."""

    public_key: Optional[str] = Field(default=UNSET, alias="PublicKey")
    """The public key material."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """If you used Amazon EC2 to create the key pair, this is the date and time when the key was created, in ISO 8601
    date-time format, in the UTC time zone. If you imported an existing key pair to Amazon EC2, this is the date and
    time the key was imported, in ISO 8601 date-time format, in the UTC time zone."""

    key_name: Optional[str] = Field(default=UNSET, alias="KeyName")
    """The name of the key pair."""

    key_fingerprint: Optional[str] = Field(default=UNSET, alias="KeyFingerprint")
    """If you used CreateKeyPair to create the key pair: For RSA key pairs, the key fingerprint is the SHA-1 digest of
    the DER encoded private key. For ED25519 key pairs, the key fingerprint is the base64-encoded SHA-256 digest, which
    is the default for OpenSSH, starting with OpenSSH 6.8. If you used ImportKeyPair to provide Amazon Web Services the
    public key: For RSA key pairs, the key fingerprint is the MD5 public key fingerprint as specified in section 4 of
    RFC4716. For ED25519 key pairs, the key fingerprint is the base64-encoded SHA-256 digest, which is the default for
    OpenSSH, starting with Open"""


class KeyPairInfoDict(TypedDict):
    key_pair_id: NotRequired[str]
    key_type: NotRequired[KeyTypeKeyPairInfoOrStr]
    tags: NotRequired[list[TagModelDict]]
    public_key: NotRequired[str]
    create_time: NotRequired[RFC3339DateTime]
    key_name: NotRequired[str]
    key_fingerprint: NotRequired[str]
