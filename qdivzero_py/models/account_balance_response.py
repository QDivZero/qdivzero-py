from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountBalanceResponse")


@_attrs_define
class AccountBalanceResponse:
    """
    Attributes:
        account_id (str | Unset):
        ai_credits (float | Unset):
        ai_credits_remaining (float | Unset):
        balance (float | Unset):
    """

    account_id: str | Unset = UNSET
    ai_credits: float | Unset = UNSET
    ai_credits_remaining: float | Unset = UNSET
    balance: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        ai_credits = self.ai_credits

        ai_credits_remaining = self.ai_credits_remaining

        balance = self.balance

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_id is not UNSET:
            field_dict["account_id"] = account_id
        if ai_credits is not UNSET:
            field_dict["ai_credits"] = ai_credits
        if ai_credits_remaining is not UNSET:
            field_dict["ai_credits_remaining"] = ai_credits_remaining
        if balance is not UNSET:
            field_dict["balance"] = balance

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_id = d.pop("account_id", UNSET)

        ai_credits = d.pop("ai_credits", UNSET)

        ai_credits_remaining = d.pop("ai_credits_remaining", UNSET)

        balance = d.pop("balance", UNSET)

        account_balance_response = cls(
            account_id=account_id,
            ai_credits=ai_credits,
            ai_credits_remaining=ai_credits_remaining,
            balance=balance,
        )

        account_balance_response.additional_properties = d
        return account_balance_response

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
