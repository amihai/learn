import json

class ResultCompressor:
    def __init__(self, counter, max_tokens=150000):
        self.counter = counter
        self.max_tokens = max_tokens

    def compress(self, result):
        raw = json.dumps(result, ensure_ascii=False, default=str)
        tokens = self.counter.encoder.encode(raw)
        if len(tokens) <= self.max_tokens:
            return result

        half = self.max_tokens // 2
        return {
            "truncated": True,
            "original_tokens": len(tokens),
            "head": self.counter.encoder.decode(tokens[:half]),
            "tail": self.counter.encoder.decode(tokens[-half:])
        }
