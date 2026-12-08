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
from ..models.action_create_secondary_network_request import (
    ActionCreateSecondaryNetworkRequest,
    ActionCreateSecondaryNetworkRequestDict,
)
from ..models.action_delete_secondary_network_request import (
    ActionDeleteSecondaryNetworkRequest,
    ActionDeleteSecondaryNetworkRequestDict,
)
from ..models.action_describe_secondary_networks_request import (
    ActionDescribeSecondaryNetworksRequest,
    ActionDescribeSecondaryNetworksRequestDict,
)
from ..server.server import Server


class SecondaryNetworkApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SecondaryNetworkApiWithRawResponse(client, server, auth)

    def create_secondary_network(
        self,
        body: ActionCreateSecondaryNetworkRequest | ActionCreateSecondaryNetworkRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a secondary network. The allowed size for a secondary network CIDR block is between /28 netmask (16
        IP addresses) and /12 netmask (1,048,576 IP addresses).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_secondary_network(body, request_options=request_options))

    def delete_secondary_network(
        self,
        body: ActionDeleteSecondaryNetworkRequest | ActionDeleteSecondaryNetworkRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a secondary network. You must delete all secondary subnets in the secondary network before you can
        delete the secondary network.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_secondary_network(body, request_options=request_options))

    def describe_secondary_networks(
        self,
        body: ActionDescribeSecondaryNetworksRequest | ActionDescribeSecondaryNetworksRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more secondary networks.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_secondary_networks(body, request_options=request_options))

    @property
    def with_raw_response(self) -> SecondaryNetworkApiWithRawResponse:
        return self._with_raw_response


class AsyncSecondaryNetworkApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSecondaryNetworkApiWithRawResponse(client, server, auth)

    async def create_secondary_network(
        self,
        body: ActionCreateSecondaryNetworkRequest | ActionCreateSecondaryNetworkRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a secondary network. The allowed size for a secondary network CIDR block is between /28 netmask (16
        IP addresses) and /12 netmask (1,048,576 IP addresses).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_secondary_network(body, request_options=request_options))

    async def delete_secondary_network(
        self,
        body: ActionDeleteSecondaryNetworkRequest | ActionDeleteSecondaryNetworkRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a secondary network. You must delete all secondary subnets in the secondary network before you can
        delete the secondary network.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_secondary_network(body, request_options=request_options))

    async def describe_secondary_networks(
        self,
        body: ActionDescribeSecondaryNetworksRequest | ActionDescribeSecondaryNetworksRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more secondary networks.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_secondary_networks(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSecondaryNetworkApiWithRawResponse:
        return self._with_raw_response


class SecondaryNetworkApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_secondary_network(
        self,
        body: ActionCreateSecondaryNetworkRequest | ActionCreateSecondaryNetworkRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a secondary network. The allowed size for a secondary network CIDR block is between /28 netmask (16
        IP addresses) and /12 netmask (1,048,576 IP addresses).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateSecondaryNetwork"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateSecondaryNetworkRequest | ActionCreateSecondaryNetworkRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_secondary_network(
        self,
        body: ActionDeleteSecondaryNetworkRequest | ActionDeleteSecondaryNetworkRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a secondary network. You must delete all secondary subnets in the secondary network before you can
        delete the secondary network.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSecondaryNetwork"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteSecondaryNetworkRequest | ActionDeleteSecondaryNetworkRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_secondary_networks(
        self,
        body: ActionDescribeSecondaryNetworksRequest | ActionDescribeSecondaryNetworksRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more secondary networks.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSecondaryNetworks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeSecondaryNetworksRequest | ActionDescribeSecondaryNetworksRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncSecondaryNetworkApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_secondary_network(
        self,
        body: ActionCreateSecondaryNetworkRequest | ActionCreateSecondaryNetworkRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a secondary network. The allowed size for a secondary network CIDR block is between /28 netmask (16
        IP addresses) and /12 netmask (1,048,576 IP addresses).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateSecondaryNetwork"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateSecondaryNetworkRequest | ActionCreateSecondaryNetworkRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_secondary_network(
        self,
        body: ActionDeleteSecondaryNetworkRequest | ActionDeleteSecondaryNetworkRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a secondary network. You must delete all secondary subnets in the secondary network before you can
        delete the secondary network.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSecondaryNetwork"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteSecondaryNetworkRequest | ActionDeleteSecondaryNetworkRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_secondary_networks(
        self,
        body: ActionDescribeSecondaryNetworksRequest | ActionDescribeSecondaryNetworksRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more secondary networks.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSecondaryNetworks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeSecondaryNetworksRequest | ActionDescribeSecondaryNetworksRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
