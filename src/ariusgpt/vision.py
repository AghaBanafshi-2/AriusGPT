"""Optional screenshot analysis using a local vision-language model."""
from __future__ import annotations

from pathlib import Path


class VisionModel:
    """Lazy-loaded Hugging Face Qwen2.5-VL adapter.

    Model weights are not bundled. The first run downloads them from Hugging Face.
    Check the model card and hardware requirements before use.
    """

    def __init__(self, model_id: str, max_new_tokens: int = 256) -> None:
        self.model_id = model_id
        self.max_new_tokens = max_new_tokens
        self._processor = None
        self._model = None

    def _load(self) -> None:
        try:
            import torch
            from transformers import AutoProcessor, Qwen2_5_VLForConditionalGeneration
        except ImportError as exc:
            raise RuntimeError(
                "Vision dependencies missing. Install requirements-vision.txt."
            ) from exc

        self._processor = AutoProcessor.from_pretrained(self.model_id)
        dtype = torch.float16 if torch.cuda.is_available() else torch.float32
        self._model = Qwen2_5_VLForConditionalGeneration.from_pretrained(
            self.model_id,
            torch_dtype=dtype,
            device_map="auto",
        )

    def describe(
        self,
        image_path: str | Path,
        prompt: str = (
            "Describe the visible game screen. Identify visible UI labels, "
            "buttons, counters, customer states, and possible next steps. "
            "Do not guess details that are not visible."
        ),
    ) -> str:
        path = Path(image_path)
        if not path.is_file():
            raise FileNotFoundError(path)
        if self._model is None or self._processor is None:
            self._load()

        try:
            from qwen_vl_utils import process_vision_info
        except ImportError as exc:
            raise RuntimeError(
                "qwen-vl-utils is missing. Install requirements-vision.txt."
            ) from exc

        messages = [{
            "role": "user",
            "content": [
                {"type": "image", "image": str(path)},
                {"type": "text", "text": prompt},
            ],
        }]
        text = self._processor.apply_chat_template(
            messages, tokenize=False, add_generation_prompt=True
        )
        image_inputs, video_inputs = process_vision_info(messages)
        inputs = self._processor(
            text=[text],
            images=image_inputs,
            videos=video_inputs,
            padding=True,
            return_tensors="pt",
        )
        inputs = inputs.to(self._model.device)
        output = self._model.generate(
            **inputs, max_new_tokens=self.max_new_tokens
        )
        generated = output[:, inputs.input_ids.shape[1]:]
        return self._processor.batch_decode(
            generated, skip_special_tokens=True
        )[0].strip()
