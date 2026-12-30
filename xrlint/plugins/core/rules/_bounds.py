#  Copyright © 2025-2026 Brockmann Consult GmbH and contributors.
#  This software is distributed under the terms and conditions of the
#  MIT license (https://mit-license.org/).

import xarray as xr


def get_bounds_var_names(dataset: xr.Dataset) -> set[str]:
    """Return the names of variables referenced as coordinate bounds."""
    return {
        bounds
        for coord in dataset.coords.values()
        if isinstance(bounds := coord.attrs.get("bounds"), str) and bounds
    }
