import json


def calculate(a: float, b: float, op: str) -> float:
    op_norm = (op or "").strip().lower()
    if op_norm == "add":
        return a + b
    if op_norm in ("sub", "subtract"):
        return a - b
    if op_norm in ("mul", "multiply"):
        return a * b
    if op_norm in ("div", "divide"):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    raise ValueError(f"Unsupported operation: {op}")


def lambda_handler(event, context):
    headers = {"Content-Type": "application/json"}
    try:
        params = {}
        if event.get("queryStringParameters"):
            params = event["queryStringParameters"]
        elif event.get("body"):
            params = json.loads(event["body"]) if isinstance(event["body"], str) else event["body"]
        elif event.get("pathParameters"):
            params = event["pathParameters"]

        if not isinstance(params, dict) or not all(k in params and params[k] is not None for k in ("a", "b", "op")):
            return {
                "statusCode": 400,
                "headers": headers,
                "body": json.dumps({"error": "Missing required parameters: a, b, op"}),
            }

        a = float(params["a"])
        b = float(params["b"])
        op = str(params["op"])
        result = calculate(a, b, op)
        return {
            "statusCode": 200,
            "headers": headers,
            "body": json.dumps({"a": a, "b": b, "op": op, "result": result}),
        }
    except (ValueError, TypeError, json.JSONDecodeError) as ex:
        return {
            "statusCode": 400,
            "headers": headers,
            "body": json.dumps({"error": str(ex)}),
        }
