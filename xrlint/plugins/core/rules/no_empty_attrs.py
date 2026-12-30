#  Copyright © 2025-2026 Brockmann Consult GmbH and contributors.
#  This software is distributed under the terms and conditions of the
#  MIT license (https://mit-license.org/).

from xrlint.node import AttrsNode, VariableNode
from xrlint.plugins.core.plugin import plugin
from xrlint.plugins.core.rules._bounds import get_bounds_var_names
from xrlint.result import Suggestion
from xrlint.rule import RuleContext, RuleOp


@plugin.define_rule(
    "no-empty-attrs",
    version="1.0.0",
    type="suggestion",
    description="Every dataset element should have metadata that describes it.",
)
class NoEmptyAttrs(RuleOp):
    def validate_attrs(self, ctx: RuleContext, node: AttrsNode):
        if not node.attrs:
            if isinstance(
                node.parent, VariableNode
            ) and node.parent.name in get_bounds_var_names(ctx.dataset):
                return
            ctx.report(
                "Missing metadata, attributes are empty.",
                suggestions=[
                    Suggestion(
                        desc=(
                            "Make sure to add appropriate metadata"
                            " attributes to dataset elements."
                        )
                    )
                ],
            )
