# -*- coding: utf-8 -*-
# :Project:   python-rapidjson -- default= callback mutating the container being dumped
# :License:   MIT License
#

import rapidjson


def test_default_clears_dict_owning_list():
    # The list under "a" is referenced only by the dict. Calling clear() on the dict
    # from default= drops the last reference to the list while dumps() is still
    # iterating over it; the list (and its items) must stay alive until it is done.
    class Obj:
        pass

    dct = {}

    def default(o):
        dct.clear()
        _ = [object() for _ in range(64)]
        return [7, 8, 9]

    dct["a"] = [Obj(), 2, 3]
    dct["b"] = 5

    assert rapidjson.dumps(dct, default=default) == '{"a":[[7,8,9],2,3]}'


def test_default_clears_dict_owning_tuple():
    # Same as above, with a tuple instead of a list.
    class Obj:
        pass

    dct = {}

    def default(o):
        dct.clear()
        _ = [object() for _ in range(64)]
        return [7, 8, 9]

    dct["a"] = (Obj(), 2, 3)
    dct["b"] = 5

    assert rapidjson.dumps(dct, default=default) == '{"a":[[7,8,9],2,3]}'
