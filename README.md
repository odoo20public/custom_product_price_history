# Product Sales & Purchase Price History (Odoo 20 Community)

Technical module: `custom_product_price_history`

## Features
- Product form buttons open that product's confirmed sales and purchase history.
- Sales history lists customer, order, order date, product, quantity and unit price.
- Purchase history lists vendor, order, order date, product, quantity and unit price.
- Optional "Previous Price" and "Previous ... Date" columns are available on Sales Order and Purchase Order lines.
- Previous price is matched to the same product, customer/vendor and company, using an earlier confirmed document.
- History is informational: it does not overwrite Odoo's price_unit or interfere with pricelists/vendor pricelists.
- Cancelled quotations/orders and draft documents are excluded.

## Installation
1. Copy `custom_product_price_history` into your Odoo 20 custom addons directory.
2. Restart the Odoo service.
3. Enable developer mode, open Apps, click **Update Apps List**.
4. Search for **Product Sales & Purchase Price History** and install it.
5. Ensure users have the relevant Sales/Purchase access rights.

## Important compatibility note
This module is authored against the standard Odoo 18+ view conventions (including `list` subviews) and standard Sales/Purchase models. Since Odoo 20 Community builds may differ, test it on a staging database first. If an inherited view external ID or XPath differs in your exact Odoo 20 build, adjust that view inheritance to match the installed base view.

## Suggested acceptance tests
1. Confirm a Sales Order for a customer and product.
2. Confirm a second Sales Order for the same customer/product at a different price.
3. Open a new quotation for that customer/product and inspect the optional Previous Price column.
4. Open the product form and click Sales Price History.
5. Repeat the same process with a confirmed Purchase Order and vendor.
6. Verify another customer/vendor and another company do not leak into the selected partner/company's previous-price value.
