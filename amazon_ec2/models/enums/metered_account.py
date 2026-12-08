from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MeteredAccount(str, Enum):
    """A metered account is an Amazon Web Services account that is charged for active IP addresses managed in IPAM. For
    more information, see Enable cost distribution in the Amazon VPC IPAM User Guide. Possible values: ipam-owner
    (default): The Amazon Web Services account which owns the IPAM is charged for all active IP addresses managed in
    IPAM. resource-owner: The Amazon Web Services account that owns the IP address is charged for the active IP
    address."""

    IPAM_OWNER = "ipam-owner"
    RESOURCE_OWNER = "resource-owner"

    __str__ = str.__str__


MeteredAccountOrStr: TypeAlias = Annotated[MeteredAccount | str, open_enum_validator(MeteredAccount)]
