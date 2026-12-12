from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.service_health_report import ServiceHealthReport
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/health/services",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ServiceHealthReport | None:
    if response.status_code == 200:
        response_200 = ServiceHealthReport.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if response.status_code == 503:
        response_503 = ServiceHealthReport.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ServiceHealthReport]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | ServiceHealthReport]:
    """Microservice health

     Public health snapshot of platform services and their basic infrastructure dependencies. No token,
    browser session or account lookup is required. Uses existing internal service credentials and
    parallel standard gRPC Health/List calls with 1.5 second service deadlines and a two second overall
    deadline. Partial results remain available when a service fails. The ordinary public IP rate limit
    applies.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ServiceHealthReport]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Any | ServiceHealthReport | None:
    """Microservice health

     Public health snapshot of platform services and their basic infrastructure dependencies. No token,
    browser session or account lookup is required. Uses existing internal service credentials and
    parallel standard gRPC Health/List calls with 1.5 second service deadlines and a two second overall
    deadline. Partial results remain available when a service fails. The ordinary public IP rate limit
    applies.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ServiceHealthReport
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | ServiceHealthReport]:
    """Microservice health

     Public health snapshot of platform services and their basic infrastructure dependencies. No token,
    browser session or account lookup is required. Uses existing internal service credentials and
    parallel standard gRPC Health/List calls with 1.5 second service deadlines and a two second overall
    deadline. Partial results remain available when a service fails. The ordinary public IP rate limit
    applies.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ServiceHealthReport]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Any | ServiceHealthReport | None:
    """Microservice health

     Public health snapshot of platform services and their basic infrastructure dependencies. No token,
    browser session or account lookup is required. Uses existing internal service credentials and
    parallel standard gRPC Health/List calls with 1.5 second service deadlines and a two second overall
    deadline. Partial results remain available when a service fails. The ordinary public IP rate limit
    applies.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ServiceHealthReport
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
