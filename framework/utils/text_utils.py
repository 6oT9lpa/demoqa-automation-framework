class TextUtils:
    @staticmethod
    def normalize(value: str) -> str:
        return " ".join(value.split())
