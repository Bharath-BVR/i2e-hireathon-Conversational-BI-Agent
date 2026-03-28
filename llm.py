import ollama
import re

schema = """

Database Schema:

orders(order_id,user_id,order_number,order_dow,order_hour_of_day,days_since_prior_order)

order_products(order_id,product_id,add_to_cart_order,reordered)

products(product_id,product_name,aisle_id,department_id)

aisles(aisle_id,aisle)

departments(department_id,department)

Relationships:

orders.order_id = order_products.order_id
order_products.product_id = products.product_id
products.aisle_id = aisles.aisle_id
products.department_id = departments.department_id

"""

def extract_sql(text):

    match = re.search(r"(SELECT .*?;)", text, re.DOTALL | re.IGNORECASE)

    if match:
        return match.group(1)

    return text


def generate_sql(question):

    prompt = f"""

Return ONLY SQL query.

Do not explain.

Use DuckDB SQL.

Schema:
{schema}

Question:
{question}

SQL:
"""

    response = ollama.chat(

        model="llama3",

        messages=[
            {"role":"user","content":prompt}
        ]

    )

    sql = response["message"]["content"]

    return extract_sql(sql)