import inspect


class Depends:
    def __init__(self, dependency):
        self.dependency = dependency


def resolve(func, _depth=0, **extra):
    prefix = "  " * _depth
    print(f"{prefix}→ {func.__name__}()")
    kwargs = {}
    for name, param in inspect.signature(func).parameters.items():
        if isinstance(param.default, Depends):
            result = resolve(param.default.dependency, _depth + 1)
            print(f"{prefix}  ✔ {name} = {result!r}")
            kwargs[name] = result
    return func(**extra, **kwargs)
