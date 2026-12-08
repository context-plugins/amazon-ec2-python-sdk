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
from ..models.action_create_placement_group_request import (
    ActionCreatePlacementGroupRequest,
    ActionCreatePlacementGroupRequestDict,
)
from ..models.action_delete_placement_group_request import (
    ActionDeletePlacementGroupRequest,
    ActionDeletePlacementGroupRequestDict,
)
from ..models.action_describe_placement_groups_request import (
    ActionDescribePlacementGroupsRequest,
    ActionDescribePlacementGroupsRequestDict,
)
from ..server.server import Server


class PlacementGroupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PlacementGroupApiWithRawResponse(client, server, auth)

    def create_placement_group(
        self,
        body: ActionCreatePlacementGroupRequest | ActionCreatePlacementGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a placement group in which to launch instances. The strategy of the placement group determines how
        the instances are organized within the group. A cluster placement group is a logical grouping of instances
        within a single Availability Zone that benefit from low network latency, high network throughput. A spread
        placement group places instances on distinct hardware. A partition placement group places groups of instances in
        different partitions, where instances in one partition do not share the same hardware with instances in another
        partition. A precision-time placement group places instances on supported hardware with direct access to
        high-precision time sources in Amazon Web Services infrastructure. For more information, see Placement groups in
        the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_placement_group(body, request_options=request_options))

    def delete_placement_group(
        self,
        body: ActionDeletePlacementGroupRequest | ActionDeletePlacementGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified placement group. You must terminate all instances in the placement group before you can
        delete the placement group. You cannot delete a placement group that is a parent of a cluster placement group.
        Delete the cluster placement groups first. For more information, see Placement groups in the Amazon EC2 User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_placement_group(body, request_options=request_options))

    def describe_placement_groups(
        self,
        body: ActionDescribePlacementGroupsRequest | ActionDescribePlacementGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified placement groups or all of your placement groups. To describe a specific placement
        group that is shared with your account, you must specify the ID of the placement group using the GroupId
        parameter. Specifying the name of a shared placement group using the GroupNames parameter will result in an
        error. For more information, see Placement groups in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_placement_groups(body, request_options=request_options))

    @property
    def with_raw_response(self) -> PlacementGroupApiWithRawResponse:
        return self._with_raw_response


class AsyncPlacementGroupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPlacementGroupApiWithRawResponse(client, server, auth)

    async def create_placement_group(
        self,
        body: ActionCreatePlacementGroupRequest | ActionCreatePlacementGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a placement group in which to launch instances. The strategy of the placement group determines how
        the instances are organized within the group. A cluster placement group is a logical grouping of instances
        within a single Availability Zone that benefit from low network latency, high network throughput. A spread
        placement group places instances on distinct hardware. A partition placement group places groups of instances in
        different partitions, where instances in one partition do not share the same hardware with instances in another
        partition. A precision-time placement group places instances on supported hardware with direct access to
        high-precision time sources in Amazon Web Services infrastructure. For more information, see Placement groups in
        the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_placement_group(body, request_options=request_options))

    async def delete_placement_group(
        self,
        body: ActionDeletePlacementGroupRequest | ActionDeletePlacementGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified placement group. You must terminate all instances in the placement group before you can
        delete the placement group. You cannot delete a placement group that is a parent of a cluster placement group.
        Delete the cluster placement groups first. For more information, see Placement groups in the Amazon EC2 User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_placement_group(body, request_options=request_options))

    async def describe_placement_groups(
        self,
        body: ActionDescribePlacementGroupsRequest | ActionDescribePlacementGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified placement groups or all of your placement groups. To describe a specific placement
        group that is shared with your account, you must specify the ID of the placement group using the GroupId
        parameter. Specifying the name of a shared placement group using the GroupNames parameter will result in an
        error. For more information, see Placement groups in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_placement_groups(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPlacementGroupApiWithRawResponse:
        return self._with_raw_response


class PlacementGroupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_placement_group(
        self,
        body: ActionCreatePlacementGroupRequest | ActionCreatePlacementGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a placement group in which to launch instances. The strategy of the placement group determines how
        the instances are organized within the group. A cluster placement group is a logical grouping of instances
        within a single Availability Zone that benefit from low network latency, high network throughput. A spread
        placement group places instances on distinct hardware. A partition placement group places groups of instances in
        different partitions, where instances in one partition do not share the same hardware with instances in another
        partition. A precision-time placement group places instances on supported hardware with direct access to
        high-precision time sources in Amazon Web Services infrastructure. For more information, see Placement groups in
        the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreatePlacementGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreatePlacementGroupRequest | ActionCreatePlacementGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_placement_group(
        self,
        body: ActionDeletePlacementGroupRequest | ActionDeletePlacementGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified placement group. You must terminate all instances in the placement group before you can
        delete the placement group. You cannot delete a placement group that is a parent of a cluster placement group.
        Delete the cluster placement groups first. For more information, see Placement groups in the Amazon EC2 User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeletePlacementGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeletePlacementGroupRequest | ActionDeletePlacementGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_placement_groups(
        self,
        body: ActionDescribePlacementGroupsRequest | ActionDescribePlacementGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified placement groups or all of your placement groups. To describe a specific placement
        group that is shared with your account, you must specify the ID of the placement group using the GroupId
        parameter. Specifying the name of a shared placement group using the GroupNames parameter will result in an
        error. For more information, see Placement groups in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribePlacementGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribePlacementGroupsRequest | ActionDescribePlacementGroupsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncPlacementGroupApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_placement_group(
        self,
        body: ActionCreatePlacementGroupRequest | ActionCreatePlacementGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a placement group in which to launch instances. The strategy of the placement group determines how
        the instances are organized within the group. A cluster placement group is a logical grouping of instances
        within a single Availability Zone that benefit from low network latency, high network throughput. A spread
        placement group places instances on distinct hardware. A partition placement group places groups of instances in
        different partitions, where instances in one partition do not share the same hardware with instances in another
        partition. A precision-time placement group places instances on supported hardware with direct access to
        high-precision time sources in Amazon Web Services infrastructure. For more information, see Placement groups in
        the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreatePlacementGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreatePlacementGroupRequest | ActionCreatePlacementGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_placement_group(
        self,
        body: ActionDeletePlacementGroupRequest | ActionDeletePlacementGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified placement group. You must terminate all instances in the placement group before you can
        delete the placement group. You cannot delete a placement group that is a parent of a cluster placement group.
        Delete the cluster placement groups first. For more information, see Placement groups in the Amazon EC2 User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeletePlacementGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeletePlacementGroupRequest | ActionDeletePlacementGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_placement_groups(
        self,
        body: ActionDescribePlacementGroupsRequest | ActionDescribePlacementGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified placement groups or all of your placement groups. To describe a specific placement
        group that is shared with your account, you must specify the ID of the placement group using the GroupId
        parameter. Specifying the name of a shared placement group using the GroupNames parameter will result in an
        error. For more information, see Placement groups in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribePlacementGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribePlacementGroupsRequest | ActionDescribePlacementGroupsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
