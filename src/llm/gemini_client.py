import os
import json
import time
import hashlib
import logging
import mimetypes
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types, errors
from pydantic import BaseModel, ValidationError


ROOT = Path(__file__).resolve().parents[2]

load_dotenv(ROOT / ".env")

MODEL_NAME = "gemini-3.5-flash-lite"
TEMPERATURE = 0


def get_client():
    """Initialize the Gemini API connection."""
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key not found.")

    return genai.Client(api_key=api_key)


def generate_response(contents, config=None):
    """Preserve compatibility with existing scripts."""
    client = get_client()

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=contents,
        config=config
    )

    return response.text


class LLMClient:
    """Shared multimodal LLM client."""

    def __init__(self):
        self.client = get_client()
        self.model = MODEL_NAME
        self.invalid_responses = 0

        self.cache = ROOT / ".cache" / "llm"
        self.cache.mkdir(parents=True, exist_ok=True)

        outputs = ROOT / "outputs"
        outputs.mkdir(exist_ok=True)

        self.logger = logging.getLogger("plds.llm")
        self.logger.setLevel(logging.INFO)

        if not self.logger.handlers:
            handler = logging.FileHandler(
                outputs / "llm_usage.log",
                encoding="utf-8"
            )

            handler.setFormatter(logging.Formatter(
                "%(asctime)s %(levelname)s %(message)s"
            ))

            self.logger.addHandler(handler)

    def _generate(
        self,
        prompt: str,
        schema: type[BaseModel],
        media: bytes = b"",
        mime_type: str = ""
    ) -> dict:
        """Generate, validate and cache JSON responses."""

        cache_key = hashlib.sha256(
            (
                self.model + prompt + mime_type
                + str(TEMPERATURE)
                + json.dumps(
                    schema.model_json_schema(),
                    sort_keys=True
                )
            ).encode("utf-8") + media
        ).hexdigest()

        cache_file = self.cache / f"{cache_key}.json"

        if cache_file.exists():
            self.logger.info("Cache hit")

            return schema.model_validate_json(
                cache_file.read_text(encoding="utf-8")
            ).model_dump(mode="json")

        contents = [prompt]

        if media:
            contents.append(
                types.Part.from_bytes(
                    data=media,
                    mime_type=mime_type
                )
            )

        for attempt in range(3):
            try:
                start = time.perf_counter()

                response = self.client.models.generate_content(
                    model=self.model,
                    contents=contents,
                    config=types.GenerateContentConfig(
                        temperature=TEMPERATURE,
                        response_mime_type="application/json",
                        response_schema=schema
                    )
                )

                elapsed = time.perf_counter() - start
                usage = response.usage_metadata

                input_tokens = getattr(
                    usage, "prompt_token_count", 0
                ) or 0

                output_tokens = getattr(
                    usage, "candidates_token_count", 0
                ) or 0

                thinking_tokens = getattr(
                    usage, "thoughts_token_count", 0
                ) or 0

                estimated_cost = (
                    input_tokens * 0.30
                    + (output_tokens + thinking_tokens) * 2.50
                ) / 1_000_000

                self.logger.info(
                    f"Model: {self.model} | "
                    f"Input tokens: {input_tokens} | "
                    f"Output tokens: {output_tokens} | "
                    f"Thinking tokens: {thinking_tokens} | "
                    f"Estimated paid cost: ${estimated_cost:.6f} | "
                    f"Processing time: {elapsed:.2f}s"
                )

                result = schema.model_validate_json(
                    response.text or ""
                ).model_dump(mode="json")

                cache_file.write_text(
                    json.dumps(
                        result,
                        ensure_ascii=False,
                        indent=4
                    ),
                    encoding="utf-8"
                )

                return result

            except ValidationError:
                self.invalid_responses += 1
                self.logger.warning("Invalid JSON response")

                if attempt == 2:
                    raise

            except errors.APIError as error:
                self.logger.error(
                    f"API error: {error.code}"
                )

                if attempt == 2 or error.code not in (
                    429, 500, 502, 503, 504
                ):
                    raise

            time.sleep(2 ** (attempt + 1))

        raise RuntimeError("Generation failed")

    def analyze_text(
        self,
        prompt: str,
        schema: type[BaseModel]
    ) -> dict:
        """Perform text analysis."""
        return self._generate(prompt, schema)

    def analyze_image(
        self,
        path: str,
        prompt: str,
        schema: type[BaseModel]
    ) -> dict:
        """Perform image analysis."""

        mime_type = mimetypes.guess_type(path)[0]

        if not mime_type or not mime_type.startswith("image/"):
            raise ValueError("Unsupported image format")

        return self._generate(
            prompt,
            schema,
            Path(path).read_bytes(),
            mime_type
        )

    def transcribe_audio(
        self,
        path: str,
        prompt: str,
        schema: type[BaseModel]
    ) -> dict:
        """Perform speech transcription."""

        return self._generate(
            prompt,
            schema,
            Path(path).read_bytes(),
            "audio/wav"
        )