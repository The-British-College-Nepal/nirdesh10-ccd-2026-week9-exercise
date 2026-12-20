# Week 9 AWS Lambda & API Gateway Deployment Evidence

Fill out every field below after deploying `lambda_function.py` to **AWS Lambda (Python 3.12)**, connecting **Amazon API Gateway**, testing live, and deleting the API & Lambda function.

- **Student Name:** Nirdesh Neupane
- **Student ID:** 77576131
- **AWS Region:** ap-southeast-2
- **Lambda Function Name:** ccd-calculator-lambda-nirdesh
- **API Gateway Invoke URL:** https://g2oauzrm8c.execute-api.ap-southeast-2.amazonaws.com/prod
- **Cleanup Confirmed (API Gateway & Lambda Deleted):** Yes (API Gateway `g2oauzrm8c`, Lambda `ccd-calculator-lambda-nirdesh`, and IAM role `ccd-lambda-calc-role-nirdesh` deleted)

## Reflection & Observations
1. Sample `curl` commands and JSON responses from the live API Gateway endpoint:
   ```bash
   curl "https://g2oauzrm8c.execute-api.ap-southeast-2.amazonaws.com/prod/calc?a=12&b=8&op=add"
   # HTTP 200 -> {"a": 12.0, "b": 8.0, "op": "add", "result": 20.0}

   curl -X POST "https://g2oauzrm8c.execute-api.ap-southeast-2.amazonaws.com/prod/calc" \
     -H "Content-Type: application/json" -d '{"a": 15, "b": 3, "op": "div"}'
   # HTTP 200 -> {"a": 15.0, "b": 3.0, "op": "div", "result": 5.0}

   curl "https://g2oauzrm8c.execute-api.ap-southeast-2.amazonaws.com/prod/calc/mul/6/7"
   # HTTP 200 -> {"a": 6.0, "b": 7.0, "op": "mul", "result": 42.0}

   curl "https://g2oauzrm8c.execute-api.ap-southeast-2.amazonaws.com/prod/calc?a=10&b=0&op=div"
   # HTTP 400 -> {"error": "Cannot divide by zero"}
   ```
2. AWS Lambda uses a pure pay-per-use serverless billing model: you are charged only for the number of requests and the exact compute duration (measured in 1 ms increments based on allocated memory), with zero cost when the function is idle. In contrast, EC2 and Elastic Beanstalk keep underlying virtual machines running continuously and bill for every running hour whether traffic arrives or not.
3. Two IAM mechanisms work together:
   - The **Lambda execution role** (`ccd-lambda-calc-role-nirdesh` with trust principal `lambda.amazonaws.com` and managed policy `AWSLambdaBasicExecutionRole`) lets Lambda write execution logs to Amazon CloudWatch Logs.
   - A **resource-based policy** added via `aws lambda add-permission` grants `apigateway.amazonaws.com` the `lambda:InvokeFunction` permission scoped to `arn:aws:execute-api:ap-southeast-2:699933109195:g2oauzrm8c/*/*/*`.
4. A **cold start** happens when Lambda has no warm execution environment available and must allocate a microVM, load the Python 3.12 runtime, and initialize `lambda_function.py` before handling the request. It matters most for latency-sensitive synchronous APIs with sporadic traffic or large runtimes/dependencies, though pure-Python functions have very fast cold starts compared to heavier runtimes.
5. After testing, I ran `aws apigateway delete-rest-api`, `aws lambda delete-function`, detached `AWSLambdaBasicExecutionRole`, and deleted `ccd-lambda-calc-role-nirdesh`. Verification commands `aws apigateway get-rest-apis --region ap-southeast-2 --query 'items[*].name'` and `aws lambda list-functions --region ap-southeast-2 --query 'Functions[*].FunctionName'` both returned `[]`.
