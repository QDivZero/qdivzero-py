from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cell_gemma_assay_genes import CellGemmaAssayGenes
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    assay: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/cellgemma/assays/{assay}/genes".format(
            assay=quote(str(assay), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CellGemmaAssayGenes | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = CellGemmaAssayGenes.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CellGemmaAssayGenes | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    assay: str,
    *,
    client: AuthenticatedClient,
) -> Response[CellGemmaAssayGenes | ErrorResponse]:
    """List the gene symbols for a CellGemma assay

    Args:
        assay (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CellGemmaAssayGenes | ErrorResponse]
    """

    kwargs = _get_kwargs(
        assay=assay,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    assay: str,
    *,
    client: AuthenticatedClient,
) -> CellGemmaAssayGenes | ErrorResponse | None:
    """List the gene symbols for a CellGemma assay

    Args:
        assay (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CellGemmaAssayGenes | ErrorResponse
    """

    return sync_detailed(
        assay=assay,
        client=client,
    ).parsed


async def asyncio_detailed(
    assay: str,
    *,
    client: AuthenticatedClient,
) -> Response[CellGemmaAssayGenes | ErrorResponse]:
    """List the gene symbols for a CellGemma assay

    Args:
        assay (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CellGemmaAssayGenes | ErrorResponse]
    """

    kwargs = _get_kwargs(
        assay=assay,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    assay: str,
    *,
    client: AuthenticatedClient,
) -> CellGemmaAssayGenes | ErrorResponse | None:
    """List the gene symbols for a CellGemma assay

    Args:
        assay (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CellGemmaAssayGenes | ErrorResponse
    """

    return (
        await asyncio_detailed(
            assay=assay,
            client=client,
        )
    ).parsed
