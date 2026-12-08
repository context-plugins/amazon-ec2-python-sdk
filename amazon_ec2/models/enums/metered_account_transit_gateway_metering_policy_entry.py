from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MeteredAccountTransitGatewayMeteringPolicyEntry(str, Enum):
    """The Amazon Web Services account ID to which the metered traffic is attributed."""

    SOURCE_ATTACHMENT_OWNER = "source-attachment-owner"
    DESTINATION_ATTACHMENT_OWNER = "destination-attachment-owner"
    TRANSIT_GATEWAY_OWNER = "transit-gateway-owner"

    __str__ = str.__str__


MeteredAccountTransitGatewayMeteringPolicyEntryOrStr: TypeAlias = Annotated[
    MeteredAccountTransitGatewayMeteringPolicyEntry | str,
    open_enum_validator(MeteredAccountTransitGatewayMeteringPolicyEntry),
]
