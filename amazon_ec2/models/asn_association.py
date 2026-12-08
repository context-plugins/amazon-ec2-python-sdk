from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_ipam_byoasn_api import StateAmazonElasticComputeCloudIpamByoasnApiOrStr


class AsnAssociation(SdkBaseModel):
    asn: Optional[str] = Field(default=UNSET, alias="Asn")
    """The association's ASN."""

    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The association's CIDR."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The association's status message."""

    state: Optional[StateAmazonElasticComputeCloudIpamByoasnApiOrStr] = Field(default=UNSET, alias="State")
    """The association's state."""


class AsnAssociationDict(TypedDict):
    asn: NotRequired[str]
    cidr: NotRequired[str]
    status_message: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudIpamByoasnApiOrStr]
