# Expected extraction results

## Issue types

`payment_pending`, `double_charge`, `wrong_item`, `damaged_item`, `not_delivered`, `refund_request`

## Urgency rules

- **high**: money taken wrongly (charged but no order, double charge) or a hard deadline (gift, event)
- **medium**: wrong or damaged item, late delivery without a deadline
- **low**: questions or minor issues
- If an email has two problems, the correct issue_type is the MORE SERIOUS one (the higher-urgency one).

`order_id` is the numeric part only (`#100045`, `order no 100045` and `ORD-100045` all mean `100045`).

## Answers

| File | order_id | issue_type | urgency | Why (one short line) |
|---|---|---|---|---|
| 01_payment_pending_polite_urgent.txt | 100231 | payment_pending | high | Money taken but order stuck pending, plus a wedding on Saturday; polite tone doesn't lower urgency |
| 02_double_charge_caps.txt | 100388 | double_charge | high | Charged twice for one order; written as "ORDER NO" in all caps |
| 03_wrong_item_short.txt | 100412 | wrong_item | medium | Received the wrong size and style, no deadline mentioned |
| 04_damaged_item_iphone.txt | 100457 | damaged_item | medium | Vase arrived smashed; customer says no rush |
| 05_not_delivered_rambling.txt | 100503 | not_delivered | medium | Order number buried mid-paragraph; 3 weeks late with no deadline ("not in any particular hurry"); a refund is only mentioned as a fallback |
| 06_refund_request_question.txt | 100529 | refund_request | low | Asks whether a working lamp can be returned; a question, nothing wrong with the item |
| 07_double_charge_and_damaged.txt | 100561 | double_charge | high | TWO problems: damaged speaker (medium) and double charge (high); the more serious one wins |
| 08_not_delivered_no_order_number.txt | None | not_delivered | high | No order number anywhere (only an email address); birthday gift with a Friday deadline |
