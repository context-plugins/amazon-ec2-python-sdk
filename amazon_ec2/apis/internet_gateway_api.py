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
from ..models.action_attach_internet_gateway_request import (
    ActionAttachInternetGatewayRequest,
    ActionAttachInternetGatewayRequestDict,
)
from ..models.action_create_internet_gateway_request import (
    ActionCreateInternetGatewayRequest,
    ActionCreateInternetGatewayRequestDict,
)
from ..models.action_delete_internet_gateway_request import (
    ActionDeleteInternetGatewayRequest,
    ActionDeleteInternetGatewayRequestDict,
)
from ..models.action_describe_internet_gateways_request import (
    ActionDescribeInternetGatewaysRequest,
    ActionDescribeInternetGatewaysRequestDict,
)
from ..models.action_detach_internet_gateway_request import (
    ActionDetachInternetGatewayRequest,
    ActionDetachInternetGatewayRequestDict,
)
from ..server.server import Server


class InternetGatewayApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InternetGatewayApiWithRawResponse(client, server, auth)

    def attach_internet_gateway(
        self,
        body: ActionAttachInternetGatewayRequest | ActionAttachInternetGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches an internet gateway or a virtual private gateway to a VPC, enabling connectivity between the
        internet and the VPC. For more information, see Internet gateways in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.attach_internet_gateway(body, request_options=request_options))

    def create_internet_gateway(
        self,
        body: ActionCreateInternetGatewayRequest | ActionCreateInternetGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an internet gateway for use with a VPC. After creating the internet gateway, you attach it to a VPC
        using AttachInternetGateway. For more information, see Internet gateways in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_internet_gateway(body, request_options=request_options))

    def delete_internet_gateway(
        self,
        body: ActionDeleteInternetGatewayRequest | ActionDeleteInternetGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified internet gateway. You must detach the internet gateway from the VPC before you can
        delete it.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_internet_gateway(body, request_options=request_options))

    def describe_internet_gateways(
        self,
        body: ActionDescribeInternetGatewaysRequest | ActionDescribeInternetGatewaysRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your internet gateways. The default is to describe all your internet gateways. Alternatively, you
        can specify specific internet gateway IDs or filter the results to include only the internet gateways that match
        specific criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_internet_gateways(body, request_options=request_options))

    def detach_internet_gateway(
        self,
        body: ActionDetachInternetGatewayRequest | ActionDetachInternetGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches an internet gateway from a VPC, disabling connectivity between the internet and the VPC. The VPC
        must not contain any running instances with Elastic IP addresses or public IPv4 addresses.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.detach_internet_gateway(body, request_options=request_options))

    @property
    def with_raw_response(self) -> InternetGatewayApiWithRawResponse:
        return self._with_raw_response


class AsyncInternetGatewayApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInternetGatewayApiWithRawResponse(client, server, auth)

    async def attach_internet_gateway(
        self,
        body: ActionAttachInternetGatewayRequest | ActionAttachInternetGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches an internet gateway or a virtual private gateway to a VPC, enabling connectivity between the
        internet and the VPC. For more information, see Internet gateways in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.attach_internet_gateway(body, request_options=request_options))

    async def create_internet_gateway(
        self,
        body: ActionCreateInternetGatewayRequest | ActionCreateInternetGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an internet gateway for use with a VPC. After creating the internet gateway, you attach it to a VPC
        using AttachInternetGateway. For more information, see Internet gateways in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_internet_gateway(body, request_options=request_options))

    async def delete_internet_gateway(
        self,
        body: ActionDeleteInternetGatewayRequest | ActionDeleteInternetGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified internet gateway. You must detach the internet gateway from the VPC before you can
        delete it.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_internet_gateway(body, request_options=request_options))

    async def describe_internet_gateways(
        self,
        body: ActionDescribeInternetGatewaysRequest | ActionDescribeInternetGatewaysRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your internet gateways. The default is to describe all your internet gateways. Alternatively, you
        can specify specific internet gateway IDs or filter the results to include only the internet gateways that match
        specific criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_internet_gateways(body, request_options=request_options))

    async def detach_internet_gateway(
        self,
        body: ActionDetachInternetGatewayRequest | ActionDetachInternetGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches an internet gateway from a VPC, disabling connectivity between the internet and the VPC. The VPC
        must not contain any running instances with Elastic IP addresses or public IPv4 addresses.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.detach_internet_gateway(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncInternetGatewayApiWithRawResponse:
        return self._with_raw_response


class InternetGatewayApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_internet_gateway(
        self,
        body: ActionAttachInternetGatewayRequest | ActionAttachInternetGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Attaches an internet gateway or a virtual private gateway to a VPC, enabling connectivity between the
        internet and the VPC. For more information, see Internet gateways in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachInternetGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAttachInternetGatewayRequest | ActionAttachInternetGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_internet_gateway(
        self,
        body: ActionCreateInternetGatewayRequest | ActionCreateInternetGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an internet gateway for use with a VPC. After creating the internet gateway, you attach it to a VPC
        using AttachInternetGateway. For more information, see Internet gateways in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateInternetGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateInternetGatewayRequest | ActionCreateInternetGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_internet_gateway(
        self,
        body: ActionDeleteInternetGatewayRequest | ActionDeleteInternetGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified internet gateway. You must detach the internet gateway from the VPC before you can
        delete it.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteInternetGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteInternetGatewayRequest | ActionDeleteInternetGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_internet_gateways(
        self,
        body: ActionDescribeInternetGatewaysRequest | ActionDescribeInternetGatewaysRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your internet gateways. The default is to describe all your internet gateways. Alternatively, you
        can specify specific internet gateway IDs or filter the results to include only the internet gateways that match
        specific criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeInternetGateways"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeInternetGatewaysRequest | ActionDescribeInternetGatewaysRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def detach_internet_gateway(
        self,
        body: ActionDetachInternetGatewayRequest | ActionDetachInternetGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Detaches an internet gateway from a VPC, disabling connectivity between the internet and the VPC. The VPC
        must not contain any running instances with Elastic IP addresses or public IPv4 addresses.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachInternetGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDetachInternetGatewayRequest | ActionDetachInternetGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncInternetGatewayApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_internet_gateway(
        self,
        body: ActionAttachInternetGatewayRequest | ActionAttachInternetGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Attaches an internet gateway or a virtual private gateway to a VPC, enabling connectivity between the
        internet and the VPC. For more information, see Internet gateways in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachInternetGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAttachInternetGatewayRequest | ActionAttachInternetGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_internet_gateway(
        self,
        body: ActionCreateInternetGatewayRequest | ActionCreateInternetGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an internet gateway for use with a VPC. After creating the internet gateway, you attach it to a VPC
        using AttachInternetGateway. For more information, see Internet gateways in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateInternetGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateInternetGatewayRequest | ActionCreateInternetGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_internet_gateway(
        self,
        body: ActionDeleteInternetGatewayRequest | ActionDeleteInternetGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified internet gateway. You must detach the internet gateway from the VPC before you can
        delete it.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteInternetGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteInternetGatewayRequest | ActionDeleteInternetGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_internet_gateways(
        self,
        body: ActionDescribeInternetGatewaysRequest | ActionDescribeInternetGatewaysRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your internet gateways. The default is to describe all your internet gateways. Alternatively, you
        can specify specific internet gateway IDs or filter the results to include only the internet gateways that match
        specific criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeInternetGateways"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeInternetGatewaysRequest | ActionDescribeInternetGatewaysRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def detach_internet_gateway(
        self,
        body: ActionDetachInternetGatewayRequest | ActionDetachInternetGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Detaches an internet gateway from a VPC, disabling connectivity between the internet and the VPC. The VPC
        must not contain any running instances with Elastic IP addresses or public IPv4 addresses.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachInternetGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDetachInternetGatewayRequest | ActionDetachInternetGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
