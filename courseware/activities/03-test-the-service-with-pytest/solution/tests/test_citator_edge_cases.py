import pytest

from caselaw.models import CourtLevel, TreatmentKind
from caselaw.services.citator_rules import signal_for
from tests.support import view

TRIAL, APPELLATE, SUPREME = CourtLevel.TRIAL, CourtLevel.APPELLATE, CourtLevel.SUPREME


@pytest.mark.parametrize(
    ("citing_level", "cited_level", "expected"),
    [
        (APPELLATE, APPELLATE, "negative"),
        (SUPREME, APPELLATE, "negative"),
        (SUPREME, TRIAL, "negative"),
        (TRIAL, TRIAL, "negative"),
        (TRIAL, APPELLATE, "caution"),
        (APPELLATE, SUPREME, "caution"),
        (TRIAL, SUPREME, "caution"),
    ],
)
def test_overruling_depends_on_the_courts_levels(
    citing_level: CourtLevel, cited_level: CourtLevel, expected: str
) -> None:
    views = [
        view(TreatmentKind.OVERRULED, citing_level=citing_level, cited_level=cited_level),
    ]

    assert signal_for(views).signal == expected


def test_an_overruling_by_a_lower_court_names_that_case() -> None:
    views = [
        view(
            TreatmentKind.OVERRULED,
            citing_case_id="CASE-9010",
            citing_level=TRIAL,
            cited_level=SUPREME,
        )
    ]

    signal = signal_for(views)

    assert signal.signal == "caution"
    assert signal.case_ids == ("CASE-9010",)


def test_a_valid_overruling_wins_over_criticism_and_following() -> None:
    views = [
        view(TreatmentKind.FOLLOWED, citing_case_id="CASE-9001"),
        view(TreatmentKind.CRITICIZED, citing_case_id="CASE-9002"),
        view(TreatmentKind.OVERRULED, citing_case_id="CASE-9003", citing_level=SUPREME),
    ]

    signal = signal_for(views)

    assert signal.signal == "negative"
    assert signal.case_ids == ("CASE-9003",)


def test_a_lower_court_overruling_ranks_with_criticism_ahead_of_following() -> None:
    views = [
        view(TreatmentKind.FOLLOWED, citing_case_id="CASE-9001"),
        view(TreatmentKind.OVERRULED, citing_case_id="CASE-9002", citing_level=TRIAL),
    ]

    assert signal_for(views).signal == "caution"


@pytest.mark.parametrize(
    ("kinds", "expected"),
    [
        ([TreatmentKind.FOLLOWED, TreatmentKind.CRITICIZED], "caution"),
        ([TreatmentKind.FOLLOWED, TreatmentKind.QUESTIONED], "caution"),
        ([TreatmentKind.FOLLOWED, TreatmentKind.DISTINGUISHED], "positive"),
        ([TreatmentKind.CITED, TreatmentKind.CITED], "neutral"),
        ([TreatmentKind.DISTINGUISHED, TreatmentKind.CRITICIZED], "caution"),
    ],
)
def test_rule_order_when_treatments_are_mixed(kinds: list[TreatmentKind], expected: str) -> None:
    views = [
        view(kind, citing_case_id=f"CASE-90{index:02d}") for index, kind in enumerate(kinds, 1)
    ]

    assert signal_for(views).signal == expected


def test_distinguished_once_is_not_enough_for_caution() -> None:
    assert signal_for([view(TreatmentKind.DISTINGUISHED)]).signal == "neutral"


def test_distinguished_twice_by_the_same_case_counts_once() -> None:
    views = [
        view(TreatmentKind.DISTINGUISHED, citing_case_id="CASE-9001"),
        view(TreatmentKind.DISTINGUISHED, citing_case_id="CASE-9001"),
    ]

    assert signal_for(views).signal == "neutral"


def test_distinguished_by_two_different_cases_is_caution() -> None:
    views = [
        view(TreatmentKind.DISTINGUISHED, citing_case_id="CASE-9001"),
        view(TreatmentKind.DISTINGUISHED, citing_case_id="CASE-9002"),
    ]

    signal = signal_for(views)

    assert signal.signal == "caution"
    assert signal.case_ids == ("CASE-9001", "CASE-9002")


def test_no_treatments_is_neutral() -> None:
    assert signal_for([]).signal == "neutral"


def test_signal_for_with_no_rules_reports_that_none_applied() -> None:
    signal = signal_for([view(TreatmentKind.FOLLOWED)], rules=())

    assert signal.signal == "neutral"
    assert signal.reason == "No rule applied."
