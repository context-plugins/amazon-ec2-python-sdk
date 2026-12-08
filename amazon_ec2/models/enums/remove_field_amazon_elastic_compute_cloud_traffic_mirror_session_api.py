from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RemoveFieldAmazonElasticComputeCloudTrafficMirrorSessionApi(str, Enum):
    PACKET_LENGTH = "packet-length"
    DESCRIPTION = "description"
    VIRTUAL_NETWORK_ID = "virtual-network-id"

    __str__ = str.__str__


RemoveFieldAmazonElasticComputeCloudTrafficMirrorSessionApiOrStr: TypeAlias = Annotated[
    RemoveFieldAmazonElasticComputeCloudTrafficMirrorSessionApi | str,
    open_enum_validator(RemoveFieldAmazonElasticComputeCloudTrafficMirrorSessionApi),
]
