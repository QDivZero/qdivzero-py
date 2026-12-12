from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cell_gemma_assay_request import CellGemmaAssayRequest
from ...models.cellgemma_prediction import CellgemmaPrediction
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    *,
    body: CellGemmaAssayRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/cellgemma/predictions",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CellgemmaPrediction | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = CellgemmaPrediction.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 413:
        response_413 = ErrorResponse.from_dict(response.json())

        return response_413

    if response.status_code == 415:
        response_415 = ErrorResponse.from_dict(response.json())

        return response_415

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ErrorResponse.from_dict(response.json())

        return response_429

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = ErrorResponse.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CellgemmaPrediction | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CellGemmaAssayRequest,
) -> Response[CellgemmaPrediction | ErrorResponse]:
    """Predict a CellGemma response with a published assay decoder

     Uses a public control ID or a submitted normalized expression profile and the selected assay's
    chemical, genetic, cytokine or clinical perturbations. Chemical prompts use a fixed 0.5 µM reference
    condition. Optional outputs include the full profile and expression for up to 20 target genes.

    Args:
        body (CellGemmaAssayRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CellgemmaPrediction | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CellGemmaAssayRequest,
) -> CellgemmaPrediction | ErrorResponse | None:
    """Predict a CellGemma response with a published assay decoder

     Uses a public control ID or a submitted normalized expression profile and the selected assay's
    chemical, genetic, cytokine or clinical perturbations. Chemical prompts use a fixed 0.5 µM reference
    condition. Optional outputs include the full profile and expression for up to 20 target genes.

    Args:
        body (CellGemmaAssayRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CellgemmaPrediction | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CellGemmaAssayRequest,
) -> Response[CellgemmaPrediction | ErrorResponse]:
    """Predict a CellGemma response with a published assay decoder

     Uses a public control ID or a submitted normalized expression profile and the selected assay's
    chemical, genetic, cytokine or clinical perturbations. Chemical prompts use a fixed 0.5 µM reference
    condition. Optional outputs include the full profile and expression for up to 20 target genes.

    Args:
        body (CellGemmaAssayRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CellgemmaPrediction | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CellGemmaAssayRequest,
) -> CellgemmaPrediction | ErrorResponse | None:
    """Predict a CellGemma response with a published assay decoder

     Uses a public control ID or a submitted normalized expression profile and the selected assay's
    chemical, genetic, cytokine or clinical perturbations. Chemical prompts use a fixed 0.5 µM reference
    condition. Optional outputs include the full profile and expression for up to 20 target genes.

    Args:
        body (CellGemmaAssayRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CellgemmaPrediction | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
