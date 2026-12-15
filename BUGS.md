# Billing Bug Fixes

| # | Function | What goes wrong | Cause in the code | Fix | How I found it |
|---|---|---|---|---|---|
| 1 | `round_up_kg` | Fractional weights are rounded down instead of up. | `int(weight_kg)` removes the decimal part. | Replaced `int()` with `math.ceil()`. | The starter test expected 3 for 2.3 kg but returned 2. AI helped explain the difference between truncation and upward rounding. |
| 2 | `chargeable_weight` | The smaller weight is used for billing. | `min()` selects the lower of actual and volumetric weight. | Replaced `min()` with `max()`. | AI-assisted regression tests compared actual and volumetric weights. For an actual weight of 2 kg and volumetric weight of 4.8 kg, the correct result was 5 kg. |
| 3 | `parse_amount` | Amounts containing commas raise ValueError. | Commas remain in the string before integer conversion. | Added `.replace(",", "")` before conversion. | Tested currency inputs with AI assistance, including Rs 1,250. Verified that the corrected function returned 1250. |
| 4 | `discount_percent` | Incorrect discounts are applied at exact threshold amounts. | The `>` comparison excludes threshold values. | Changed `>` to `>=`. | Used AI-assisted boundary tests at 5000 and 20000. Verified that the corrected discounts were 5% and 10%. |
| 5 | `add_line` | Separate invoices share entries from earlier calls. | The default empty list is reused across function calls. | Changed the default to `None` and initialized a new list when needed. | AI explained the mutable default argument problem. Tested separate calls and verified that each returned an independent invoice list. |
| 6 | `invoice_total` | The first invoice line is missing from the subtotal. | The loop starts at index 1 instead of 0. | Changed the loop to `range(len(lines))`. | Used regression tests with invoice amounts of 3000 and 2500. Verified the corrected subtotal of 5500 and final total of 6165. |
