from odoo import api, fields, models


class PurchaseOrderLine(models.Model):
    _inherit = "purchase.order.line"

    previous_unit_price = fields.Float(
        string="Previous Unit Price",
        digits="Product Price",
        compute="_compute_previous_unit_price",
        store=True,
        copy=False,
    )

    @api.depends("product_id", "order_id.partner_id")
    def _compute_previous_unit_price(self):
        Line = self.env["purchase.order.line"]
        min_dt = fields.Datetime.from_string("1970-01-01 00:00:00")
        for record in self:
            if not record.product_id:
                record.previous_unit_price = 0.0
                continue

            domain = [
                ("order_id.state", "in", ["purchase", "done"]),
                ("product_id", "=", record.product_id.id),
                ("display_type", "=", False),
            ]
            # Uncomment the 2 lines below if you only want the same vendor's latest price:
            # if record.order_id.partner_id:
            #     domain.append(("order_id.partner_id", "=", record.order_id.partner_id.id))
            if record.order_id._origin.id:
                domain.append(("order_id", "!=", record.order_id._origin.id))

            prev_lines = Line.search(domain, order="id desc")
            if prev_lines:
                latest_line = max(
                    prev_lines,
                    key=lambda rec: (rec.order_id.date_order or min_dt, rec.id),
                )
                record.previous_unit_price = latest_line.price_unit
            else:
                record.previous_unit_price = 0.0

    def show_product_purchase_lines(self):
        self.ensure_one()
        domain = [
            ("order_id.state", "in", ["purchase", "done"]),
            ("product_id", "=", self.product_id.id),
            ("display_type", "=", False),
        ]
        if self.order_id._origin.id:
            domain.append(("order_id", "!=", self.order_id._origin.id))

        lines = self.env["purchase.order.line"].search(domain, order="id desc")
        return {
            "type": "ir.actions.act_window",
            "view_mode": "list",
            "res_model": "purchase.order.line",
            "name": f"Purchase History - {self.product_id.display_name}",
            "views": [
                (
                    self.env.ref(
                        "custom_product_price_history.custom_purchase_order_line_tree"
                    ).id,
                    "list",
                ),
            ],
            "domain": [("id", "in", lines.ids)],
            "target": "new",
        }