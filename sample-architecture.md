# Sample AWS Architecture for Testing

This file describes a sample AWS architecture that you can create as a diagram and test with the Assessment Tool.

## Sample Architecture: E-commerce Web Application

### Components:
1. **Route53** - DNS routing
2. **CloudFront** - CDN for static content
3. **Application Load Balancer (ALB)** - Load balancing
4. **EC2 Instances** - Web servers (across multiple AZs)
5. **RDS** - MySQL database (Multi-AZ)
6. **S3** - Static content storage
7. **ElastiCache** - Redis caching layer
8. **VPC** - Virtual private cloud
9. **CloudWatch** - Monitoring and logging

### Test Parameters:
- **Workload Type**: Web Application
- **TPS**: 5000
- **Traffic Pattern**: Seasonal
- **Latency Requirements**: Near real-time (<1s)
- **Availability SLA**: 99.99%
- **Scalability Needs**: Auto-scaling
- **Cost Constraints**: Moderate budget
- **Operational Excellence**: High

### Expected Recommendations:
- Consider Lambda for serverless components
- Implement DynamoDB for better performance
- Add WAF for security
- Use Reserved Instances for cost optimization
- Implement infrastructure as code

You can create a simple diagram with these services and upload it to test the assessment tool.