from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConfigurationStateAmazonElasticComputeCloudLocalGatewayVirtualInterfaceGroupApi(str, Enum):
    """The current state of the local gateway virtual interface group."""

    PENDING = "pending"
    INCOMPLETE = "incomplete"
    AVAILABLE = "available"
    DELETING = "deleting"
    DELETED = "deleted"

    __str__ = str.__str__


ConfigurationStateAmazonElasticComputeCloudLocalGatewayVirtualInterfaceGroupApiOrStr: TypeAlias = Annotated[
    ConfigurationStateAmazonElasticComputeCloudLocalGatewayVirtualInterfaceGroupApi | str,
    open_enum_validator(ConfigurationStateAmazonElasticComputeCloudLocalGatewayVirtualInterfaceGroupApi),
]
