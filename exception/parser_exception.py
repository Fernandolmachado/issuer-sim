class IsoParseError(Exception):
    def __init__(self, message: str, partial_iso: dict = None, field: int = None, stage: str = None):
        self.message = message
        self.partial_iso = partial_iso or {}
        self.field = field
        self.stage = stage
        super().__init__(self.__str__())

    def __str__(self):
        base = f"IsoParserError"
        if self.stage:
            base += f"[{self.stage}]"
        if self.field is not None:
            base += f"(DE{self.field})"
        return f"{base}: {self.message}"
