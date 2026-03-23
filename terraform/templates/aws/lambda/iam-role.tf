# resource "aws_iam_role" "iam_for_lambda" {
#   name               = "FSX_Monitoring-LambdaExecutionRole"
#   assume_role_policy = file("files/iam-role-policy.json")
# }

# resource "aws_iam_policy" "iam_policy_xray" {
#   name   = "${aws_iam_role.iam_for_lambda.name}-XRAYTracingRole"
#   policy = file("files/iam-xray-policy.json")
# }

# resource "aws_iam_role_policy_attachment" "iam_attach_read_fsx" {
#   role       = aws_iam_role.iam_for_lambda.name
#   policy_arn = "arn:aws:iam::aws:policy/AmazonFSxReadOnlyAccess"
# }

# resource "aws_iam_role_policy_attachment" "iam_attach_logging" {
#   role       = aws_iam_role.iam_for_lambda.name
#   policy_arn = "arn:aws:iam::aws:policy/CloudWatchLambdaInsightsExecutionRolePolicy"
# }

# resource "aws_iam_role_policy_attachment" "iam_attach_xray" {
#   role       = aws_iam_role.iam_for_lambda.name
#   policy_arn = aws_iam_policy.iam_policy_xray.arn
# }