# Data Dictionary

| File | What it is | Rows | Used in step | Notes |
|---|---|---|---|---|
| `raw/shopify_help/canceling_orders.txt` | Shopify Help Center: Canceling orders | text | 3 | Order states, cancellation restrictions, payment status changes |
| `raw/shopify_help/refunding_orders.txt` | Shopify Help Center: Refunding orders | text | 3 | Refund methods, store credit, gift cards, over-refund, chargebacks |
| `raw/shopify_help/return_cancellation_rules.txt` | Shopify Help Center: Setting up return and cancellation rules | text | 3 | Return windows, final sale, fees, markets, EU (19 Jun 2026) and US (23 Oct 2026) dated rules |
| `raw/shopify_help/store_policies.txt` | Shopify Help Center: Adding store policies | text | 3, 4 | Automated policies and 17 template (Liquid) variables |
| `raw/faq_starter.csv` | Shopper-facing FAQ starter | 14 | 5 | Answers are generic: complete them with store values from the SOP Appendix A |
| `raw/customer_support_queries.csv` | Generic customer queries and replies (`query`, `response`) | 73 | 9, 11 | Use for intents, tone and test questions. Not a source of policy facts. Some topics are out of scope (subscription, account lock, billing) |
| `raw/shopify_sales_dataset.csv` | Synthetic sales orders | 60,000 | 2, 14 | Columns: order_id, order_date, customer_id, product_id, product_category, product_price, discount_percent, quantity, customer_country, traffic_source, payment_method, shipping_cost, rating, is_returned, discounted_price, revenue, profit. No email, order status or delivery date |

## Files that will be created

| File | Created in step | Owner |
|---|---|---|
| `processed/order_state_matrix.csv` | 3 | P5 |
| `processed/return_cancellation_rules.json` | 3 | P5 |
| `processed/liquid_variables.json` | 3 | P5 |
| `processed/mock_orders.csv` | 2 | P4 |
| `processed/policies/*.md` (customer-facing policy files, first draft of 18 files, to be reviewed by P5) | 4 | P1 |
| `processed/faq_final.csv` | 5 | P1 |
| `eval/test_set.csv` | 11 | P5 |
| `eval/results/*` | 12 | P5 |

## Rules

- Do not edit `raw/`. Put cleaned and generated files in `processed/`.
- Shopify Help Center text is reference material: cite it, do not republish it. Keep the repository private.
- All data is dummy or synthetic. No real customer data.
- The sales dataset looks synthetic (profit is close to revenue in many rows): do not draw real business conclusions from it.
