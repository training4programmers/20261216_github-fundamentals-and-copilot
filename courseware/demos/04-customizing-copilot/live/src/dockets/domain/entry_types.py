"""The kinds of docket entry the service records."""

from enum import StrEnum


class EntryType(StrEnum):
    COMPLAINT = "complaint"
    ANSWER = "answer"
    MOTION = "motion"
    OPPOSITION = "opposition"
    REPLY = "reply"
    ORDER = "order"
    NOTICE = "notice"
