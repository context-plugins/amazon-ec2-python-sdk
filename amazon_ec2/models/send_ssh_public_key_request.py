from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SendSshPublicKeyRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The ID of the EC2 instance."""

    instance_os_user: str = Field(alias="InstanceOSUser")
    """The OS user on the EC2 instance for whom the key can be used to authenticate."""

    ssh_public_key: str = Field(alias="SSHPublicKey")
    """The public key material. To use the public key, you must have the matching private key."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone in which the EC2 instance was launched."""


class SendSshPublicKeyRequestDict(TypedDict):
    instance_id: str
    instance_os_user: str
    ssh_public_key: str
    availability_zone: NotRequired[str]
