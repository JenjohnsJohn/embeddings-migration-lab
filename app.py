from math import isfinite


def audit(expected, vectors, dimension):
    if dimension < 1:
        raise ValueError("invalid dimension")
    keys = set(expected)
    def valid(row):
        return (isinstance(row, (tuple, list)) and len(row) == dimension
                and all(type(x) in (float, int) and isfinite(x) for x in row))
    return {"missing": sorted(keys - vectors.keys()),
            "unexpected": sorted(vectors.keys() - keys),
            "invalid": sorted(k for k in keys & vectors.keys() if not valid(vectors[k]))}
