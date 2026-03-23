resource "aws_lambda_function" "lambda_aws_config" {
  function_name    = var.lambda_name                 # obrigatório
  role             = var.lambda_role                 # obrigatório
  handler          = var.lambda_handler              # entrypoint
  filename         = var.lambda_filename             # script da função lambda
  source_code_hash = filebase64sha256("${var.lambda_filename}")
  runtime          = var.lambda_runtime
  memory_size      = var.lambda_memory_size
  timeout          = var.lambda_timeout

  description = "Lambda Function using Python to manage stopped instances."

  tags = {
    application  = var.tag_application
    billing      = var.tag_billing
    environment  = var.tag_environment
    function     = var.tag_function
    owner        = var.tag_owner
  }

  depends_on = [
    aws_cloudwatch_log_group.lambda_aws_config
  ]
}

resource "aws_cloudwatch_event_rule" "lambda_aws_config" {
  name                = var.event_name
  description         = var.description
  schedule_expression = var.schedule_expression

  tags = {
    application  = "${var.tag_application}_trigger"
    billing      = var.tag_billing
    environment  = var.tag_environment
    function     = "${var.tag_function}_trigger"
    owner        = var.tag_owner
  }
}

resource "aws_cloudwatch_log_group" "lambda_aws_config" {
  name              = "${var.group_log_name}${var.lambda_name}1"
  retention_in_days = var.retention_in_days
}

resource "aws_cloudwatch_event_target" "lambda_aws_config" {
  arn  = aws_lambda_function.lambda_aws_config.arn
  rule = aws_cloudwatch_event_rule.lambda_aws_config.name
}

resource "aws_lambda_permission" "lambda_aws_config" {
  statement_id  = var.statement_id
  action        = var.action
  function_name = aws_lambda_function.lambda_aws_config.function_name
  principal     = var.principal
  source_arn    = aws_cloudwatch_event_rule.lambda_aws_config.arn
}