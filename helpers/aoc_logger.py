import logging

from .aoc_enums import AocDay


class AocLogger(logging.Logger):
    def __init__(self, day: AocDay, tag: str = ""):
        super().__init__(name=day.name)
        self._tag = tag

        LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        formatter = logging.Formatter(LOG_FORMAT)

        # console logger
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        self.addHandler(console_handler)

        # file logger
        file_handler = logging.FileHandler(f"logs/{day.name}.log")
        file_handler.setFormatter(formatter)
        self.addHandler(file_handler)

        self.setLevel(logging.DEBUG)


class AocLoggerAdapter(logging.LoggerAdapter):
    def __init__(self, logger: AocLogger, tag: str = ""):
        super().__init__(logger, {"tag": tag})

    def process(self, msg, kwargs):
        if self.extra is not None:
            _tag = self.extra.get("tag", "")
            if _tag:
                msg = f"[{_tag}] {msg}"
            return msg, kwargs


def get_aoc_logger(day: AocDay, tag: str = "") -> AocLoggerAdapter:
    base_logger = AocLogger(day=day, tag=tag)
    return AocLoggerAdapter(logger=base_logger, tag=tag)
