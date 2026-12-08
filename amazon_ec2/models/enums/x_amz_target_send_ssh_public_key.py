from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSendSshPublicKey(str, Enum):
    AWSEC2_INSTANCE_CONNECT_SERVICE_SEND_SSH_PUBLIC_KEY = "AWSEC2InstanceConnectService.SendSSHPublicKey"

    __str__ = str.__str__


XAmzTargetSendSshPublicKeyOrStr: TypeAlias = Annotated[
    XAmzTargetSendSshPublicKey | str, open_enum_validator(XAmzTargetSendSshPublicKey)
]
