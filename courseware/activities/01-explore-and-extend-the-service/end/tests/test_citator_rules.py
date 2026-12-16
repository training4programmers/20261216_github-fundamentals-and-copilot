from caselaw.models import CourtLevel, TreatmentKind
from caselaw.services.citator_rules import signal_for
from tests.support import view


def test_overruled_by_a_higher_court_is_negative() -> None:
    views = [
        view(
            TreatmentKind.OVERRULED,
            citing_case_id="CASE-9002",
            citing_level=CourtLevel.SUPREME,
            cited_level=CourtLevel.APPELLATE,
        )
    ]

    signal = signal_for(views)

    assert signal.signal == "negative"
    assert signal.case_ids == ("CASE-9002",)


def test_criticized_is_caution_even_when_the_case_was_also_followed() -> None:
    views = [
        view(TreatmentKind.FOLLOWED),
        view(TreatmentKind.CRITICIZED, citing_case_id="CASE-9003"),
    ]

    signal = signal_for(views)

    assert signal.signal == "caution"
    assert signal.case_ids == ("CASE-9003",)


def test_followed_is_positive() -> None:
    assert (
        signal_for([view(TreatmentKind.CITED), view(TreatmentKind.FOLLOWED)]).signal == "positive"
    )


def test_no_citing_references_is_neutral() -> None:
    assert signal_for([]).signal == "neutral"
