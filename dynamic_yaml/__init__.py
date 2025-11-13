import yaml

from typing import Type


class DynamicYamlLoader(yaml.FullLoader):
    def __init__(self, stream):
        super().__init__(stream)
        self.root = None


def add_wrappers(loader: Type[DynamicYamlLoader]):
    """Adds wrapper methods to the DynamicYamlLoader class"""
    def _set_as_root(self, recursive=False):
        """Set this object as the root node of the YAML document"""
        self.root = self
        if recursive:
            # Handle recursive case if needed
            pass

    loader._set_as_root = _set_as_root


def load(stream, loader=DynamicYamlLoader, recursive=False):
    """TODO: Implement this function"""
    return yaml.load(stream, Loader=loader)


def dump(data, *args, **kwargs):
    return yaml.dump(data, *args, **kwargs)


add_wrappers(DynamicYamlLoader)
