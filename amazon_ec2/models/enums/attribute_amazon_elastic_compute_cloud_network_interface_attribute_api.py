from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeAmazonElasticComputeCloudNetworkInterfaceAttributeApi(str, Enum):
    """The attribute of the network interface. This parameter is required."""

    DESCRIPTION = "description"
    GROUP_SET = "groupSet"
    SOURCE_DEST_CHECK = "sourceDestCheck"
    ATTACHMENT = "attachment"
    ASSOCIATE_PUBLIC_IP_ADDRESS = "associatePublicIpAddress"

    __str__ = str.__str__


AttributeAmazonElasticComputeCloudNetworkInterfaceAttributeApiOrStr: TypeAlias = Annotated[
    AttributeAmazonElasticComputeCloudNetworkInterfaceAttributeApi | str,
    open_enum_validator(AttributeAmazonElasticComputeCloudNetworkInterfaceAttributeApi),
]
