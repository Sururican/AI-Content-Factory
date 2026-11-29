"""Small HTTP adapters for fal queue jobs and ElevenLabs speech."""

import json
import os
from urllib.error import URLError
from urllib.parse import quote as quote_url, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from .media import MediaProviderError, SpeechResult, VisualJob


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _request(url, headers, payload=None):
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    request = Request(url, data=data, headers=headers)
    try:
        with build_opener(_NoRedirect()).open(request, timeout=60) as response:
            return response.read(), response.headers
    except (URLError, OSError) as error:
        status = getattr(error, "code", None)
        detail = f"HTTP {status}" if status is not None else "transport error"
        raise MediaProviderError(f"Provider request failed ({detail}).") from None


def _credential(name):
    value = os.environ.get(name, "").strip()
    if not value:
        raise MediaProviderError(f"Set {name} in the process environment.")
    return value


def _queue_url(url):
    if not isinstance(url, str) or urlsplit(url).netloc != "queue.fal.run" or not url.startswith(
        "https://queue.fal.run/"
    ):
        raise MediaProviderError("fal did not return a valid queue URL.")
    return url


class FalMedia:
    def __init__(
        self,
        image_model="fal-ai/flux/schnell",
        edit_model="fal-ai/nano-banana/edit",
        video_model="fal-ai/bytedance/seedance/v1/pro/fast/image-to-video",
        *,
        ledger=None,
    ):
        self.image_model = image_model
        self.edit_model = edit_model
        self.video_model = video_model
        self.ledger = ledger

    def _json(self, url, payload=None):
        body, _ = _request(
            _queue_url(url),
            {"Authorization": f"Key {_credential('FAL_KEY')}", "Content-Type": "application/json"},
            payload,
        )
        try:
            value = json.loads(body)
        except ValueError:
            raise MediaProviderError("fal returned invalid JSON.") from None
        if not isinstance(value, dict):
            raise MediaProviderError("fal returned an unexpected response.")
        return value

    def _submit(self, model, payload, approval_id, quote):
        url = _queue_url(f"https://queue.fal.run/{model}")
        _credential("FAL_KEY")
        _reserve(self.ledger, approval_id, "fal", url, payload, quote)
        result = self._json(url, payload)
        request_id = result.get("request_id")
        if not isinstance(request_id, str) or not request_id:
            raise MediaProviderError("fal did not return a request ID.")
        return VisualJob(request_id, _queue_url(result.get("status_url")), _queue_url(result.get("response_url")))

    def submit_image(self, prompt, width, height, *, approval_id=None, quote=None):
        return self._submit(self.image_model, {
            "prompt": prompt, "image_size": {"width": width, "height": height}, "num_images": 1,
        }, approval_id, quote)

    def submit_image_edit(self, prompt, image_urls, *, approval_id=None, quote=None):
        return self._submit(self.edit_model, {
            "prompt": prompt, "image_urls": image_urls, "aspect_ratio": "9:16", "num_images": 1,
        }, approval_id, quote)

    def submit_video(self, prompt, start_image_url, seconds, *, approval_id=None, quote=None):
        return self._submit(self.video_model, {
            "prompt": prompt, "image_url": start_image_url, "duration": str(seconds),
            "resolution": "1080p", "aspect_ratio": "9:16",
        }, approval_id, quote)

    def status(self, job):
        status = self._json(job.status_url).get("status")
        if status not in ("IN_QUEUE", "IN_PROGRESS", "COMPLETED"):
            raise MediaProviderError("fal returned an unexpected job status.")
        return status

    def result(self, job):
        result = self._json(job.result_url)
        assets = result.get("images", [result.get("video")])
        if not isinstance(assets, list) or not assets or any(
            not isinstance(asset, dict) or not isinstance(asset.get("url"), str)
            or not asset["url"].startswith("https://")
            for asset in assets
        ):
            raise MediaProviderError("fal did not return downloadable media URLs.")
        return tuple(asset["url"] for asset in assets)


def _reserve(ledger, approval_id, provider, url, payload, quote):
    if ledger is None or not approval_id:
        raise MediaProviderError("A spending ledger and an explicit approval are required.")
    ledger.reserve(approval_id, provider, url, payload, quote)


class ElevenLabsSpeech:
    def __init__(self, model="eleven_flash_v2_5", *, ledger=None):
        self.model = model
        self.ledger = ledger

    def synthesize(self, text, voice_id, language, *, approval_id=None, quote=None):
        if not voice_id or not text.strip():
            raise ValueError("A voice ID and speech text are required.")
        voice = quote_url(voice_id, safe="")
        url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice}?output_format=mp3_44100_128"
        payload = {"text": text, "model_id": self.model, "language_code": language}
        key = _credential("ELEVENLABS_API_KEY")
        _reserve(self.ledger, approval_id, "elevenlabs", url, payload, quote)
        audio, headers = _request(url, {"xi-api-key": key, "Content-Type": "application/json"}, payload)
        if not audio or not headers.get("content-type", "").lower().startswith("audio/"):
            raise MediaProviderError("ElevenLabs did not return audio.")
        cost = headers.get("character-cost", "")
        return SpeechResult(audio, headers.get("request-id"), int(cost) if cost.isdecimal() else None)
