from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SendSerialConsoleSshPublicKeyRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The ID of the EC2 instance."""

    serial_port: Optional[int] = Field(default=UNSET, alias="SerialPort")
    """The serial port of the EC2 instance. Currently only port 0 is supported. Default: 0"""

    ssh_public_key: str = Field(alias="SSHPublicKey")
    """The public key material. To use the public key, you must have the matching private key. For information about the
    supported key formats and lengths, see Requirements for key pairs in the Amazon EC2 User Guide."""


class SendSerialConsoleSshPublicKeyRequestDict(TypedDict):
    instance_id: str
    serial_port: NotRequired[int]
    ssh_public_key: str
