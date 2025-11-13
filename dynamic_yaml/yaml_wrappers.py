import re

from collections.abc import Collection, Mapping, MutableMapping, MutableSequence, Sequence


class DynamicYamlObject(Collection):

    def __init__(self):
        """Initialize the dynamic YAML object with empty collection and self as root"""
        super().__setattr__('_collection', None)
        super().__setattr__('_root', self)

    def __iter__(self):
        """Iterate through the collection's items"""
        return iter(self._values())

    def __contains__(self, value: object) -> bool:
        """Check if value is in the collection"""
        return value in self._values()

    def __len__(self) -> int:
        """Return the length of the collection"""
        return len(self._values())

    def __getitem__(self, key):
        """Get item from the collection"""
        return super().__getattribute__('_collection')[key]

    def __setitem__(self, key, value):
        """Set item in the collection"""
        super().__getattribute__('_collection')[key] = value

    def __delitem__(self, key):
        """Delete item from the collection"""
        del super().__getattribute__('_collection')[key]

    def _values(self):
        """Return the collection's values"""
        return super().__getattribute__('_collection')

    def _set_as_root(self, root=None, *, recursive=False):
        """Set the root reference for this object and optionally recursively for all items"""
        if root is None:
            root = self
        super().__setattr__('_root', root)
        if recursive:
            for item in self._values():
                if isinstance(item, DynamicYamlObject):
                    item._set_as_root(root, recursive=True)


class YamlDict(DynamicYamlObject, MutableMapping):
    def __init__(self, *args, **kwargs):
        super().__init__()
        super().__setattr__('_collection', dict(*args, **kwargs))
        super().__setattr__('_root', self)

    def __getattr__(self, key):
        if key in self:
            return self[key]
        return super().__getattribute__(key)

    def __setattr__(self, key, value):
        self[key] = value

    def __delattr__(self, key):
        """TODO: Implement this function"""
        if key in self:
            del self[key]
        else:
            raise AttributeError(f"'{self.__class__.__name__}' object has no attribute '{key}'")

    def _values(self):
        return super().__getattribute__('_collection').values()


class YamlList(DynamicYamlObject, MutableSequence):
    ROOT_NAME = 'root'

    def __init__(self, *args, **kwargs):
        """Initialize the YamlList with optional list contents"""
        super().__init__()
        super().__setattr__('_collection', list(*args, **kwargs))
        super().__setattr__('_root', self)

    def __iter__(self):
        """Iterate over the internal collection"""
        yield from super().__getattribute__('_collection')

    def insert(self, index: int, object):
        """Insert an item into the list at the given index, handling YAML objects"""
        collection = super().__getattribute__('_collection')
        root = super().__getattribute__('_root')
        
        if isinstance(object, Mapping) and not isinstance(object, YamlDict):
            object = YamlDict(object)
            object._set_as_root(root)
        elif isinstance(object, Sequence) and not isinstance(object, (str, YamlList)):
            object = YamlList(object)
            object._set_as_root(root)
            
        collection.insert(index, object)

    def _values(self):
        """Return the values of the internal collection"""
        return super().__getattribute__('_collection')
