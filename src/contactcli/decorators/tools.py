import functools
import logging
import time
logger = logging.getLogger(__name__)
def log_calls(func):
    """Логировать вызов функции и его завершение."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug("Вызов %s", func.__name__)
        result = func(*args, **kwargs)
        logger.debug("%s завершена", func.__name__)
        return result
    return wrapper
def count_calls(func):
    """Считать количество вызовов (атрибут calls)."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        logger.debug("%s: вызов №%d", func.__name__, wrapper.calls)
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper
def retry(times=3, exceptions=(OSError,)):
    """Повторить вызов при временной ошибке не более times раз."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except FileNotFoundError:
                    raise
                except exceptions as error:
                    logger.warning("Попытка %d/%d: %s",
                                   attempt, times, error)
                    if attempt == times:
                        raise
        return wrapper
    return decorator
def measure_time(func):
    """Замерить время выполнения функции (новый декоратор)."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            wrapper.last_time = time.perf_counter() - start
            logger.debug("%s: %.6f с", func.__name__, wrapper.last_time)
    wrapper.last_time = 0.0
    return wrapper