output "load_balancer_url" {
  value = "http://${aws_lb.app_alb.dns_name}"
}

output "ecs_cluster_name" {
  value = aws_ecs_cluster.main.name
}

output "cloudwatch_log_group" {
  value = aws_cloudwatch_log_group.app_logs.name
}
