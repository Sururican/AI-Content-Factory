"""Contracts shared by media production and its provider adapters."""

from dataclasses import dataclass
from typing import Protocol


class MediaProviderError(RuntimeError):
    """A provider operation failed without exposing credentials or response bodies."""


@dataclass(frozen=True)
class VisualJob:
    request_id: str
    status_url: str
    result_url: str


class VisualProvider(Protocol):
    def submit_image(self, prompt: str, width: int, height: int, *,
                     approval_id: str, quote: int) -> VisualJob: ...

    def submit_image_edit(self, prompt: str, image_urls: list[str], *,
                          approval_id: str, quote: int) -> VisualJob: ...

    def submit_video(self, prompt: str, start_image_url: str, seconds: int, *,
                     approval_id: str, quote: int) -> VisualJob: ...

    def status(self, job: VisualJob) -> str: ...

    def result(self, job: VisualJob) -> tuple[str, ...]: ...


@dataclass(frozen=True)
class SpeechResult:
    audio: bytes
    request_id: str | None
    character_cost: int | None


class SpeechProvider(Protocol):
    def synthesize(self, text: str, voice_id: str, language: str | None, *,
                   approval_id: str, quote: int) -> SpeechResult: ...
