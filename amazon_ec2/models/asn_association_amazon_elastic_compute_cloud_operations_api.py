from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_asn_association import StateAsnAssociationOrStr


class AsnAssociationAmazonElasticComputeCloudOperationsApi(SdkBaseModel):
    asn: Optional[str] = Field(default=UNSET, alias="Asn")
    """The association's ASN."""

    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The association's CIDR."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The association's status message."""

    state: Optional[StateAsnAssociationOrStr] = Field(default=UNSET, alias="State")
    """The association's state."""


class AsnAssociationAmazonElasticComputeCloudOperationsApiDict(TypedDict):
    asn: NotRequired[str]
    cidr: NotRequired[str]
    status_message: NotRequired[str]
    state: NotRequired[StateAsnAssociationOrStr]
