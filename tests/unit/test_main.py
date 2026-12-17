from __future__ import annotations

from unittest.mock import MagicMock, call

import pytest

import main
from selenium.webdriver.common.by import By


class TestFillInPersonalData:
    def test_fills_identification_name_and_nationality(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.setattr(main, "NIE", "X1234567X")
        monkeypatch.setattr(main, "FULL_NAME", "JOHN DOE")
        monkeypatch.setattr(main, "NATIONALITY", "UCRANIA")
        context = MagicMock()

        main.fill_in_personal_data(context)

        assert context.send_keys.call_args_list == [
            call((By.NAME, "txtIdCitado"), "X1234567X"),
            call((By.NAME, "txtDesCitado"), "JOHN DOE"),
        ]
        context.select_option_by_text.assert_called_once_with(
            (By.NAME, "txtPaisNac"), "UCRANIA"
        )
        context.driver.execute_script.assert_called_once_with("envia()")
