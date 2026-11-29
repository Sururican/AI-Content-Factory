import json
import os
import unittest
from unittest.mock import Mock, patch

from content_factory.media import MediaProviderError
from content_factory.media_adapters import ElevenLabsSpeech, FalMedia


def response(data):
    return json.dumps(data).encode(), {}


@patch.dict(os.environ, {"FAL_KEY": "test-fal", "ELEVENLABS_API_KEY": "test-eleven"})
@patch("content_factory.media_adapters._request")
class MediaAdapterTests(unittest.TestCase):
    def setUp(self):
        self.ledger = Mock()
        self.approval = {"approval_id": "approved", "quote": 10}
        self.queue = {
            "request_id": "job-1",
            "status_url": "https://queue.fal.run/fal-ai/flux/requests/job-1/status",
            "response_url": "https://queue.fal.run/fal-ai/flux/requests/job-1",
        }

    def test_fal_image_lifecycle(self, request):
        request.side_effect = [
            response(self.queue),
            response({"status": "COMPLETED"}),
            response({"images": [{"url": "https://example.test/image.png"}]}),
        ]
        client = FalMedia(ledger=self.ledger)
        job = client.submit_image("café", 1080, 1920, **self.approval)
        self.assertEqual(job.request_id, "job-1")
        self.assertEqual(client.status(job), "COMPLETED")
        self.assertEqual(client.result(job), ("https://example.test/image.png",))
        url, headers, body = request.call_args_list[0].args
        self.assertTrue(url.endswith("/fal-ai/flux/schnell"))
        self.assertEqual(headers["Authorization"], "Key test-fal")
        self.assertEqual(body["image_size"], {"width": 1080, "height": 1920})

    def test_fal_reference_edit_and_video(self, request):
        request.return_value = response(self.queue)
        client = FalMedia(ledger=self.ledger)
        source = "https://example.test/start.png"
        client.submit_image_edit("compose café shot", [source], **self.approval)
        job = client.submit_video("gentle push-in", source, 5, **self.approval)
        self.assertEqual(request.call_args_list[0].args[2]["image_urls"], [source])
        self.assertEqual(request.call_args_list[1].args[2]["duration"], "5")
        self.assertEqual(request.call_args_list[1].args[2]["resolution"], "1080p")
        request.return_value = response({"video": {"url": "https://example.test/take.mp4"}})
        self.assertEqual(client.result(job), ("https://example.test/take.mp4",))

    def test_fal_rejects_foreign_queue_url(self, request):
        request.return_value = response({**self.queue, "status_url": "https://example.test/status"})
        with self.assertRaisesRegex(MediaProviderError, "queue URL"):
            FalMedia(ledger=self.ledger).submit_image("café", 1080, 1920, **self.approval)
        request.assert_called_once()

    def test_elevenlabs_languages(self, request):
        request.return_value = (
            b"mock-audio",
            {"content-type": "audio/mpeg", "request-id": "speech-1", "character-cost": "15"},
        )
        client = ElevenLabsSpeech(ledger=self.ledger)
        for copy, language in (("Einen Kaffee, bitte.", "de"), ("A coffee, please.", "en")):
            with self.subTest(language=language):
                result = client.synthesize(copy, "voice-id", language, **self.approval)
                self.assertEqual((result.audio, result.request_id, result.character_cost),
                                 (b"mock-audio", "speech-1", 15))
                url, headers, body = request.call_args.args
                self.assertIn("/text-to-speech/voice-id", url)
                self.assertEqual(headers["xi-api-key"], "test-eleven")
                self.assertEqual(body, {
                    "text": copy, "model_id": "eleven_flash_v2_5", "language_code": language,
                })

    def test_missing_credentials_prevent_network(self, request):
        with patch.dict(os.environ, {"FAL_KEY": "", "ELEVENLABS_API_KEY": ""}):
            with self.assertRaisesRegex(MediaProviderError, "FAL_KEY"):
                FalMedia().submit_image("café", 1080, 1920)
            with self.assertRaisesRegex(MediaProviderError, "ELEVENLABS_API_KEY"):
                ElevenLabsSpeech().synthesize("Hallo", "voice-id", "de")
        request.assert_not_called()

    def test_elevenlabs_rejects_non_audio(self, request):
        request.return_value = (b'{"unexpected":"data"}', {"content-type": "application/json"})
        with self.assertRaisesRegex(MediaProviderError, "did not return audio"):
            ElevenLabsSpeech(ledger=self.ledger).synthesize("Hallo", "voice-id", "de", **self.approval)

    def test_paid_calls_fail_closed_without_approval(self, request):
        with self.assertRaisesRegex(MediaProviderError, "explicit approval"):
            FalMedia().submit_image("café", 1080, 1920)
        with self.assertRaisesRegex(MediaProviderError, "explicit approval"):
            ElevenLabsSpeech().synthesize("Hallo", "voice-id", "de")
        request.assert_not_called()
