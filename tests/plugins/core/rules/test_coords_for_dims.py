#  Copyright © 2025-2026 Brockmann Consult GmbH and contributors.
#  This software is distributed under the terms and conditions of the
#  MIT license (https://mit-license.org/).

import xarray as xr

from xrlint.plugins.core.rules.coords_for_dims import CoordsForDims
from xrlint.testing import RuleTest, RuleTester

valid_dataset_1 = xr.Dataset(attrs={"title": "empty"})
valid_dataset_2 = xr.Dataset(
    attrs={"title": "v-data"},
    coords={"x": xr.DataArray([0, 0.1, 0.2], dims="x", attrs={"units": "s"})},
    data_vars={"v": xr.DataArray([10, 20, 30], dims="x", attrs={"units": "m/s"})},
)
valid_dataset_3 = xr.Dataset(
    attrs={"title": "lat-bounds"},
    coords={
        "lat": xr.DataArray(
            [0.5, 1.5, 2.5],
            dims="lat",
            attrs={"units": "degrees_north", "bounds": "lat_bounds"},
        )
    },
    data_vars={
        "lat_bounds": xr.DataArray([[0, 1], [1, 2], [2, 3]], dims=("lat", "bounds"))
    },
)
invalid_dataset_2 = valid_dataset_2.drop_vars("x")


CoordsForDimsTest = RuleTester.define_test(
    "coords-for-dims",
    CoordsForDims,
    valid=[
        RuleTest(dataset=valid_dataset_1),
        RuleTest(dataset=valid_dataset_2),
        RuleTest(dataset=valid_dataset_3),
    ],
    invalid=[
        RuleTest(dataset=invalid_dataset_2, expected=1),
    ],
)
