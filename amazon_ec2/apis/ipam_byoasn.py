from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    raw_error_response,
    unwrap,
)
from ..models.action_associate_ipam_byoasn_request import (
    ActionAssociateIpamByoasnRequest,
    ActionAssociateIpamByoasnRequestDict,
)
from ..models.action_describe_ipam_byoasn_request import (
    ActionDescribeIpamByoasnRequest,
    ActionDescribeIpamByoasnRequestDict,
)
from ..models.action_disassociate_ipam_byoasn_request import (
    ActionDisassociateIpamByoasnRequest,
    ActionDisassociateIpamByoasnRequestDict,
)
from ..server.server import Server


class IpamByoasn:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IpamByoasnWithRawResponse(client, server, auth)

    def associate_ipam_byoasn(
        self,
        body: ActionAssociateIpamByoasnRequest | ActionAssociateIpamByoasnRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates your Autonomous System Number (ASN) with a BYOIP CIDR that you own in the same Amazon Web Services
        Region. For more information, see Tutorial: Bring your ASN to IPAM in the Amazon VPC IPAM guide. After the
        association succeeds, the ASN is eligible for advertisement. You can view the association with
        DescribeByoipCidrs. You can advertise the CIDR with AdvertiseByoipCidr.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.associate_ipam_byoasn(body, request_options=request_options))

    def describe_ipam_byoasn(
        self,
        body: ActionDescribeIpamByoasnRequest | ActionDescribeIpamByoasnRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your Autonomous System Numbers (ASNs), their provisioning statuses, and the BYOIP CIDRs with which
        they are associated. For more information, see Tutorial: Bring your ASN to IPAM in the Amazon VPC IPAM guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_ipam_byoasn(body, request_options=request_options))

    def disassociate_ipam_byoasn(
        self,
        body: ActionDisassociateIpamByoasnRequest | ActionDisassociateIpamByoasnRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Remove the association between your Autonomous System Number (ASN) and your BYOIP CIDR. You may want to use
        this action to disassociate an ASN from a CIDR or if you want to swap ASNs. For more information, see Tutorial:
        Bring your ASN to IPAM in the Amazon VPC IPAM guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disassociate_ipam_byoasn(body, request_options=request_options))

    @property
    def with_raw_response(self) -> IpamByoasnWithRawResponse:
        return self._with_raw_response


class AsyncIpamByoasn:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIpamByoasnWithRawResponse(client, server, auth)

    async def associate_ipam_byoasn(
        self,
        body: ActionAssociateIpamByoasnRequest | ActionAssociateIpamByoasnRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates your Autonomous System Number (ASN) with a BYOIP CIDR that you own in the same Amazon Web Services
        Region. For more information, see Tutorial: Bring your ASN to IPAM in the Amazon VPC IPAM guide. After the
        association succeeds, the ASN is eligible for advertisement. You can view the association with
        DescribeByoipCidrs. You can advertise the CIDR with AdvertiseByoipCidr.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.associate_ipam_byoasn(body, request_options=request_options))

    async def describe_ipam_byoasn(
        self,
        body: ActionDescribeIpamByoasnRequest | ActionDescribeIpamByoasnRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your Autonomous System Numbers (ASNs), their provisioning statuses, and the BYOIP CIDRs with which
        they are associated. For more information, see Tutorial: Bring your ASN to IPAM in the Amazon VPC IPAM guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_ipam_byoasn(body, request_options=request_options))

    async def disassociate_ipam_byoasn(
        self,
        body: ActionDisassociateIpamByoasnRequest | ActionDisassociateIpamByoasnRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Remove the association between your Autonomous System Number (ASN) and your BYOIP CIDR. You may want to use
        this action to disassociate an ASN from a CIDR or if you want to swap ASNs. For more information, see Tutorial:
        Bring your ASN to IPAM in the Amazon VPC IPAM guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.disassociate_ipam_byoasn(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncIpamByoasnWithRawResponse:
        return self._with_raw_response


class IpamByoasnWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_ipam_byoasn(
        self,
        body: ActionAssociateIpamByoasnRequest | ActionAssociateIpamByoasnRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates your Autonomous System Number (ASN) with a BYOIP CIDR that you own in the same Amazon Web Services
        Region. For more information, see Tutorial: Bring your ASN to IPAM in the Amazon VPC IPAM guide. After the
        association succeeds, the ASN is eligible for advertisement. You can view the association with
        DescribeByoipCidrs. You can advertise the CIDR with AdvertiseByoipCidr.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateIpamByoasn"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAssociateIpamByoasnRequest | ActionAssociateIpamByoasnRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_ipam_byoasn(
        self,
        body: ActionDescribeIpamByoasnRequest | ActionDescribeIpamByoasnRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your Autonomous System Numbers (ASNs), their provisioning statuses, and the BYOIP CIDRs with which
        they are associated. For more information, see Tutorial: Bring your ASN to IPAM in the Amazon VPC IPAM guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIpamByoasn"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeIpamByoasnRequest | ActionDescribeIpamByoasnRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def disassociate_ipam_byoasn(
        self,
        body: ActionDisassociateIpamByoasnRequest | ActionDisassociateIpamByoasnRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Remove the association between your Autonomous System Number (ASN) and your BYOIP CIDR. You may want to use
        this action to disassociate an ASN from a CIDR or if you want to swap ASNs. For more information, see Tutorial:
        Bring your ASN to IPAM in the Amazon VPC IPAM guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateIpamByoasn"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisassociateIpamByoasnRequest | ActionDisassociateIpamByoasnRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncIpamByoasnWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_ipam_byoasn(
        self,
        body: ActionAssociateIpamByoasnRequest | ActionAssociateIpamByoasnRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates your Autonomous System Number (ASN) with a BYOIP CIDR that you own in the same Amazon Web Services
        Region. For more information, see Tutorial: Bring your ASN to IPAM in the Amazon VPC IPAM guide. After the
        association succeeds, the ASN is eligible for advertisement. You can view the association with
        DescribeByoipCidrs. You can advertise the CIDR with AdvertiseByoipCidr.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateIpamByoasn"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAssociateIpamByoasnRequest | ActionAssociateIpamByoasnRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_ipam_byoasn(
        self,
        body: ActionDescribeIpamByoasnRequest | ActionDescribeIpamByoasnRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your Autonomous System Numbers (ASNs), their provisioning statuses, and the BYOIP CIDRs with which
        they are associated. For more information, see Tutorial: Bring your ASN to IPAM in the Amazon VPC IPAM guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIpamByoasn"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeIpamByoasnRequest | ActionDescribeIpamByoasnRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def disassociate_ipam_byoasn(
        self,
        body: ActionDisassociateIpamByoasnRequest | ActionDisassociateIpamByoasnRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Remove the association between your Autonomous System Number (ASN) and your BYOIP CIDR. You may want to use
        this action to disassociate an ASN from a CIDR or if you want to swap ASNs. For more information, see Tutorial:
        Bring your ASN to IPAM in the Amazon VPC IPAM guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateIpamByoasn"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisassociateIpamByoasnRequest | ActionDisassociateIpamByoasnRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
