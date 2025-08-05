from typing import List, Dict
from app.models.assessment import (
    AssessmentRequest, AssessmentResponse, ServiceDetection, PillarScore
)

class AssessmentEngine:
    def __init__(self):
        # Universal Cloud Architecture Pillars
        self.universal_pillars = [
            "Reliability & Availability",
            "Performance & Scalability", 
            "Security & Compliance",
            "Cost Optimization",
            "Operational Excellence"
        ]
        
        # Cloud-specific frameworks
        self.frameworks = {
            'aws': {
                'name': 'AWS Well-Architected Framework',
                'pillars': ["Operational Excellence", "Security", "Reliability", "Performance Efficiency", "Cost Optimization"]
            },
            'azure': {
                'name': 'Azure Well-Architected Framework',
                'pillars': ["Cost Optimization", "Operational Excellence", "Performance Efficiency", "Reliability", "Security"]
            },
            'gcp': {
                'name': 'Google Cloud Architecture Framework',
                'pillars': ["Operational Excellence", "Security", "Reliability", "Performance", "Cost Optimization"]
            },
            'multi': {
                'name': 'Universal Cloud Architecture Framework',
                'pillars': self.universal_pillars
            },
            'generic': {
                'name': 'Universal Cloud Architecture Framework',
                'pillars': self.universal_pillars
            }
        }
        
        # Universal service recommendations mapping
        self.universal_service_recommendations = {
            # Compute Services
            'serverless': {
                'cost': [
                    'Use pay-per-execution pricing model to reduce idle costs',
                    'Optimize function memory allocation based on actual usage',
                    'Implement efficient cold start strategies',
                    'Consider serverless computing for variable workloads'
                ],
                'performance': [
                    'Optimize function execution time and memory usage',
                    'Implement connection pooling for database access',
                    'Use appropriate runtime environments',
                    'Minimize deployment package size'
                ],
                'reliability': [
                    'Implement proper error handling and retry logic',
                    'Use dead letter queues for failed executions',
                    'Set appropriate timeout values',
                    'Monitor function performance and errors'
                ],
                'security': [
                    'Use least privilege access principles',
                    'Encrypt environment variables and secrets',
                    'Implement proper authentication and authorization',
                    'Regular security scanning of dependencies'
                ]
            },
            
            'virtual_machine': {
                'cost': [
                    'Right-size instances based on actual usage',
                    'Use spot/preemptible instances for fault-tolerant workloads',
                    'Implement auto-scaling to match demand',
                    'Consider reserved instances for predictable workloads'
                ],
                'performance': [
                    'Choose appropriate instance types for workload',
                    'Optimize storage performance (SSD vs HDD)',
                    'Use placement groups for low-latency networking',
                    'Monitor and optimize resource utilization'
                ],
                'reliability': [
                    'Deploy across multiple availability zones',
                    'Implement automated backup strategies',
                    'Use health checks and auto-recovery',
                    'Plan for disaster recovery scenarios'
                ],
                'security': [
                    'Keep operating systems and software updated',
                    'Implement network security groups/firewalls',
                    'Use encryption for data at rest and in transit',
                    'Regular security assessments and compliance checks'
                ]
            },
            
            'container': {
                'cost': [
                    'Use container orchestration for efficient resource usage',
                    'Implement horizontal pod autoscaling',
                    'Optimize container images for smaller size',
                    'Use multi-stage builds to reduce image size'
                ],
                'performance': [
                    'Set appropriate resource requests and limits',
                    'Use container-optimized operating systems',
                    'Implement efficient networking and storage',
                    'Monitor container performance metrics'
                ],
                'reliability': [
                    'Use rolling updates for zero-downtime deployments',
                    'Implement health checks and readiness probes',
                    'Use persistent storage for stateful applications',
                    'Plan for cluster node failures'
                ],
                'security': [
                    'Use minimal base images and scan for vulnerabilities',
                    'Implement network policies and segmentation',
                    'Use secrets management for sensitive data',
                    'Regular updates of container images and dependencies'
                ]
            },
            
            # Database Services
            'database': {
                'cost': [
                    'Choose appropriate database tier for workload',
                    'Use read replicas to distribute read traffic',
                    'Implement data lifecycle management',
                    'Optimize storage usage and cleanup unused data'
                ],
                'performance': [
                    'Optimize database queries and indexing',
                    'Use connection pooling to reduce overhead',
                    'Implement caching strategies',
                    'Monitor database performance metrics'
                ],
                'reliability': [
                    'Enable automated backups and point-in-time recovery',
                    'Use multi-region replication for high availability',
                    'Implement monitoring and alerting',
                    'Test disaster recovery procedures regularly'
                ],
                'security': [
                    'Enable encryption at rest and in transit',
                    'Use strong authentication and access controls',
                    'Implement database auditing and monitoring',
                    'Regular security updates and patches'
                ]
            },
            
            # Storage Services
            'storage': {
                'cost': [
                    'Use appropriate storage classes/tiers for data access patterns',
                    'Implement lifecycle policies for data archival',
                    'Enable compression where appropriate',
                    'Regular cleanup of unused or duplicate data'
                ],
                'performance': [
                    'Choose storage type based on IOPS requirements',
                    'Use CDN for frequently accessed content',
                    'Implement efficient data transfer methods',
                    'Monitor storage performance metrics'
                ],
                'reliability': [
                    'Enable versioning for critical data',
                    'Use cross-region replication for disaster recovery',
                    'Implement regular backup validation',
                    'Monitor storage health and capacity'
                ],
                'security': [
                    'Enable encryption for sensitive data',
                    'Implement proper access controls and permissions',
                    'Use signed URLs for temporary access',
                    'Regular access reviews and auditing'
                ]
            },
            
            # Networking Services
            'api_gateway': {
                'cost': [
                    'Optimize API call patterns and caching',
                    'Use appropriate pricing tiers',
                    'Implement rate limiting to prevent abuse',
                    'Monitor and optimize data transfer costs'
                ],
                'performance': [
                    'Implement response caching strategies',
                    'Use compression for API responses',
                    'Optimize API design for efficiency',
                    'Monitor API latency and throughput'
                ],
                'reliability': [
                    'Implement proper error handling and retries',
                    'Use health checks for backend services',
                    'Design for graceful degradation',
                    'Monitor API availability and performance'
                ],
                'security': [
                    'Implement strong authentication and authorization',
                    'Use API keys and rate limiting',
                    'Enable logging and monitoring for security events',
                    'Regular security testing and vulnerability assessments'
                ]
            },
            
            'load_balancer': {
                'cost': [
                    'Use appropriate load balancer type for traffic patterns',
                    'Optimize health check frequency',
                    'Consider cost implications of data transfer',
                    'Right-size load balancer capacity'
                ],
                'performance': [
                    'Configure appropriate load balancing algorithms',
                    'Optimize health check settings',
                    'Use sticky sessions when appropriate',
                    'Monitor load balancer performance metrics'
                ],
                'reliability': [
                    'Deploy load balancers across multiple zones',
                    'Configure proper health checks',
                    'Implement connection draining',
                    'Plan for load balancer failure scenarios'
                ],
                'security': [
                    'Use SSL/TLS termination at load balancer',
                    'Implement WAF rules for protection',
                    'Use security groups to restrict access',
                    'Regular security configuration reviews'
                ]
            },
            
            # Messaging Services
            'queue': {
                'cost': [
                    'Optimize message batch sizes',
                    'Use appropriate message retention periods',
                    'Implement efficient polling strategies',
                    'Monitor queue usage and costs'
                ],
                'performance': [
                    'Configure appropriate queue settings for throughput',
                    'Use message batching for efficiency',
                    'Implement parallel processing',
                    'Monitor queue depth and processing times'
                ],
                'reliability': [
                    'Use dead letter queues for failed messages',
                    'Implement message deduplication',
                    'Configure appropriate retry policies',
                    'Monitor queue health and processing'
                ],
                'security': [
                    'Encrypt messages in transit and at rest',
                    'Use proper access controls and permissions',
                    'Implement message validation',
                    'Regular security audits of queue access'
                ]
            },
            
            # Monitoring Services
            'monitoring': {
                'cost': [
                    'Optimize log retention and storage',
                    'Use sampling for high-volume metrics',
                    'Implement cost-effective alerting strategies',
                    'Regular review of monitoring costs'
                ],
                'performance': [
                    'Set up appropriate metrics and dashboards',
                    'Use efficient log aggregation',
                    'Implement real-time monitoring',
                    'Optimize alerting thresholds'
                ],
                'reliability': [
                    'Implement comprehensive monitoring coverage',
                    'Set up automated alerting and escalation',
                    'Use distributed tracing for complex systems',
                    'Regular testing of monitoring systems'
                ],
                'security': [
                    'Secure access to monitoring data',
                    'Implement audit logging',
                    'Use encryption for sensitive monitoring data',
                    'Regular security reviews of monitoring setup'
                ]
            }
        }
        
        # Architecture patterns detection
        self.architecture_patterns = {
            'Serverless': ['lambda', 'functions', 'cloud functions', 'serverless'],
            'Microservices': ['api gateway', 'service', 'microservice', 'container', 'kubernetes'],
            'Three-tier': ['web', 'app', 'database', 'frontend', 'backend'],
            'Event-driven': ['event', 'queue', 'pub/sub', 'messaging', 'eventbridge'],
            'Data Pipeline': ['data', 'etl', 'analytics', 'warehouse', 'pipeline']
        }

    def detect_cloud_provider_from_services(self, services: List[ServiceDetection]) -> str:
        """Detect the primary cloud provider from detected services"""
        if not services:
            return 'generic'
            
        # Count services by provider
        provider_counts = {}
        for service in services:
            provider = service.cloud_provider
            provider_counts[provider] = provider_counts.get(provider, 0) + 1
        
        # Return provider with most services, excluding 'generic'
        non_generic_providers = {k: v for k, v in provider_counts.items() if k != 'generic'}
        if non_generic_providers:
            return max(non_generic_providers, key=non_generic_providers.get)
        
        return 'generic'

    def get_assessment_framework(self, cloud_provider: str, user_selection: str) -> Dict:
        """Get the appropriate assessment framework"""
        # Use user selection if provided and not auto
        if user_selection != 'auto':
            provider_key = user_selection
        else:
            provider_key = cloud_provider
            
        # Default to universal framework if provider not found
        if provider_key not in self.frameworks:
            provider_key = 'generic'
            
        return self.frameworks[provider_key]

    async def assess_architecture(self, request: AssessmentRequest, detected_services: List[ServiceDetection]) -> AssessmentResponse:
        """Generate comprehensive cloud-agnostic architecture assessment"""
        
        # Detect cloud provider
        detected_provider = self.detect_cloud_provider_from_services(detected_services)
        
        # Get assessment framework
        framework = self.get_assessment_framework(detected_provider, request.cloud_provider)
        
        # Calculate pillar scores using universal approach with enhanced context
        pillar_scores = []
        
        for pillar_name in framework['pillars']:
            if 'Reliability' in pillar_name or pillar_name == 'Reliability':
                score = self._assess_reliability(request, detected_services)
            elif 'Performance' in pillar_name or pillar_name == 'Performance Efficiency':
                score = self._assess_performance(request, detected_services)
            elif 'Security' in pillar_name or pillar_name == 'Security':
                score = self._assess_security(request, detected_services)
            elif 'Cost' in pillar_name or pillar_name == 'Cost Optimization':
                score = self._assess_cost(request, detected_services)
            elif 'Operational' in pillar_name or pillar_name == 'Operational Excellence':
                score = self._assess_operational(request, detected_services)
            else:
                # Default assessment for unknown pillars
                score = self._assess_generic_pillar(pillar_name, request, detected_services)
            
            score.name = pillar_name  # Use framework-specific pillar name
            pillar_scores.append(score)
        
        # Calculate overall score
        overall_score = sum(score.score for score in pillar_scores) // len(pillar_scores) if pillar_scores else 50
        
        # Generate enhanced summary and recommendations based on ALL user inputs
        summary = self._generate_contextual_summary(overall_score, pillar_scores, detected_services, detected_provider, framework['name'], request)
        critical_recommendations = self._get_contextual_critical_recommendations(request, detected_services, pillar_scores)
        
        return AssessmentResponse(
            detected_services=detected_services,
            detected_cloud_provider=detected_provider,
            assessment_framework=framework['name'],
            overall_score=overall_score,
            pillar_scores=pillar_scores,
            summary=summary,
            critical_recommendations=critical_recommendations,
            estimated_cost_impact=self._estimate_contextual_cost_impact(request, detected_services),
            performance_impact=self._estimate_contextual_performance_impact(request, detected_services)
        )

    def _assess_reliability(self, request: AssessmentRequest, services: List[ServiceDetection]) -> PillarScore:
        """Assess Reliability & Availability pillar with full context"""
        score = 50  # Base score
        recommendations = []
        issues = []
        
        # BUSINESS CRITICALITY SPECIFIC REQUIREMENTS
        if request.business_criticality:
            criticality = request.business_criticality.lower()
            if 'mission critical' in criticality or 'critical' in criticality:
                score_bonus = 0
                
                # Multi-region requirements for critical systems
                if 'container' in request.deployment_preference.lower():
                    recommendations.append("Deploy across multiple AZs with Kubernetes multi-zone clusters")
                    recommendations.append("Implement pod disruption budgets (PDB) for critical workloads")
                    recommendations.append("Use persistent volumes with replication for stateful services")
                else:
                    recommendations.append("Deploy across multiple availability zones for fault tolerance")
                
                has_load_balancer = any(s.generic_type == 'load_balancer' for s in services)
                if has_load_balancer:
                    score_bonus += 15
                    recommendations.append("Load balancing supports critical system availability")
                else:
                    issues.append("Mission critical systems require load balancing")
                    recommendations.append("Implement load balancing across multiple instances/regions")
                
                score += score_bonus
        
        # AVAILABILITY SLA SPECIFIC REQUIREMENTS
        if request.availability_sla in ["99.99%", "99.999%"]:
            if 'container' in request.deployment_preference.lower():
                recommendations.append("Configure Kubernetes liveness and readiness probes")
                recommendations.append("Implement rolling updates with zero-downtime deployments")
                recommendations.append("Use multi-master control plane for cluster high availability")
            
            has_monitoring = any(s.generic_type == 'monitoring' for s in services)
            if has_monitoring:
                score += 15
                recommendations.append("Monitoring supports high availability SLA requirements")
            else:
                issues.append("High availability SLA requires comprehensive monitoring")
                recommendations.append("Implement 24/7 monitoring and alerting")
        
        # BACKUP AND RECOVERY REQUIREMENTS
        if request.backup_recovery_rpo or request.backup_recovery_rto:
            rpo = request.backup_recovery_rpo.lower() if request.backup_recovery_rpo else ""
            rto = request.backup_recovery_rto.lower() if request.backup_recovery_rto else ""
            
            has_database = any(s.generic_type in ['database', 'nosql', 'sql'] for s in services)
            if has_database:
                if 'minutes' in rpo or 'hour' in rpo:
                    recommendations.append("Implement continuous database replication for low RPO")
                    if 'container' in request.deployment_preference.lower():
                        recommendations.append("Use StatefulSets with persistent volume snapshots")
                
                if 'minutes' in rto:
                    recommendations.append("Configure automated failover for fast RTO")
                    recommendations.append("Implement database read replicas in multiple regions")
            
            if 'container' in request.deployment_preference.lower():
                recommendations.append("Implement Kubernetes backup strategies (Velero, etc.)")
                recommendations.append("Configure persistent volume backup and restore procedures")
        
        # GEOGRAPHIC SCOPE DISASTER RECOVERY
        if request.geographic_scope:
            geo = request.geographic_scope.lower()
            if 'global' in geo or 'multi-region' in geo:
                recommendations.append("Implement cross-region disaster recovery")
                if 'container' in request.deployment_preference.lower():
                    recommendations.append("Deploy Kubernetes clusters in multiple regions")
                    recommendations.append("Use cross-region persistent volume replication")
        
        # MONITORING REQUIREMENTS
        if request.monitoring_requirements:
            monitoring = request.monitoring_requirements.lower()
            if '24/7' in monitoring or 'continuous' in monitoring:
                has_monitoring = any(s.generic_type == 'monitoring' for s in services)
                if has_monitoring:
                    score += 10
                    recommendations.append("Monitoring infrastructure supports 24/7 requirements")
                else:
                    issues.append("24/7 monitoring requirement not met")
                    recommendations.append("Implement comprehensive monitoring and alerting")
        
        return PillarScore(
            name="Reliability",
            score=min(score, 100),
            max_score=100,
            recommendations=recommendations[:8],
            detected_issues=issues
        )

    def _assess_performance(self, request: AssessmentRequest, services: List[ServiceDetection]) -> PillarScore:
        """Assess Performance & Scalability pillar with full context"""
        score = 55  # Base score
        recommendations = []
        issues = []
        
        # Convert TPS to integer if it's a string
        try:
            tps_value = int(request.tps) if isinstance(request.tps, str) else request.tps
        except (ValueError, TypeError):
            tps_value = 0
        
        # DEPLOYMENT PREFERENCE SPECIFIC RECOMMENDATIONS (EKS/Containers)
        if request.deployment_preference:
            deployment = request.deployment_preference.lower()
            
            if 'container' in deployment or 'kubernetes' in deployment or 'eks' in deployment or 'k8s' in deployment:
                # Container/EKS specific recommendations
                has_containers = any(s.generic_type == 'container' for s in services)
                if has_containers:
                    score += 20
                    recommendations.append("Container services align with your Kubernetes/EKS deployment preference")
                    recommendations.append("Implement horizontal pod autoscaling (HPA) for dynamic scaling")
                    recommendations.append("Use resource requests and limits to optimize pod scheduling")
                    
                    if tps_value > 1000:
                        recommendations.append("Configure cluster autoscaling for high traffic loads")
                        recommendations.append("Implement network policies for secure pod-to-pod communication")
                else:
                    issues.append("No container services detected despite Kubernetes/EKS deployment preference")
                    recommendations.append("Migrate to containerized architecture using Kubernetes/EKS")
                    recommendations.append("Implement container orchestration for better scalability")
                    score -= 10
                    
                # Auto-scaling triggers for containers
                if request.auto_scaling_triggers:
                    recommendations.append(f"Configure HPA based on: {request.auto_scaling_triggers}")
                else:
                    recommendations.append("Define HPA triggers: CPU, memory, or custom metrics")
                    
            elif 'serverless' in deployment or 'lambda' in deployment:
                # Serverless specific recommendations
                has_serverless = any(s.generic_type == 'serverless' for s in services)
                if has_serverless:
                    score += 15
                    recommendations.append("Serverless services align with your serverless deployment preference")
                    recommendations.append("Optimize function memory allocation and execution time")
                    recommendations.append("Implement connection pooling for database connections")
                else:
                    issues.append("No serverless services detected despite serverless deployment preference")
                    recommendations.append("Consider migrating to serverless architecture for better scalability")
                    score -= 10
        
        # WORKLOAD TYPE SPECIFIC RECOMMENDATIONS
        if request.workload_type:
            workload = request.workload_type.lower()
            
            if 'microservices' in workload:
                has_api_gateway = any(s.generic_type == 'api_gateway' for s in services)
                has_load_balancer = any(s.generic_type == 'load_balancer' for s in services)
                
                if has_api_gateway:
                    score += 10
                    recommendations.append("API Gateway supports microservices architecture")
                else:
                    recommendations.append("Implement API Gateway for microservices traffic management")
                    
                if has_load_balancer:
                    score += 10
                    recommendations.append("Load balancing supports microservices distribution")
                else:
                    recommendations.append("Add load balancing for microservices high availability")
                    
            elif 'machine learning' in workload:
                recommendations.append("Consider GPU-optimized instances for ML workloads")
                recommendations.append("Implement batch processing for training workloads")
                recommendations.append("Use managed ML services for better performance")
                
            elif 'data processing' in workload:
                recommendations.append("Implement distributed data processing frameworks")
                recommendations.append("Use data lakes and warehouses for analytics")
                recommendations.append("Consider streaming data processing for real-time insights")
        
        # TRAFFIC PATTERN SPECIFIC RECOMMENDATIONS
        if request.traffic_pattern in ["Bursty", "Seasonal", "Unpredictable", "Unpredictable spikes"]:
            has_elastic_services = any(s.generic_type in ['serverless', 'container'] for s in services)
            if has_elastic_services:
                score += 15
                recommendations.append("Elastic services handle variable traffic patterns effectively")
                
                # Deployment-specific auto-scaling advice
                if 'container' in request.deployment_preference.lower():
                    recommendations.append("Configure Kubernetes HPA with predictive scaling")
                elif 'serverless' in request.deployment_preference.lower():
                    recommendations.append("Serverless automatically handles traffic spikes")
            else:
                issues.append("Variable traffic patterns require elastic scaling capabilities")
                if 'container' in request.deployment_preference.lower():
                    recommendations.append("Implement Kubernetes auto-scaling for traffic variability")
                else:
                    recommendations.append("Consider serverless or container services for traffic elasticity")
        
        # GEOGRAPHIC SCOPE CONSIDERATIONS
        if request.geographic_scope:
            if 'global' in request.geographic_scope.lower() or 'multi-region' in request.geographic_scope.lower():
                has_cdn = any('cdn' in s.service_name.lower() for s in services)
                if has_cdn:
                    score += 10
                    recommendations.append("CDN implementation supports global traffic distribution")
                else:
                    recommendations.append("Implement CDN for global performance optimization")
                    
                recommendations.append("Deploy in multiple regions for global latency optimization")
                if 'container' in request.deployment_preference.lower():
                    recommendations.append("Use multi-region Kubernetes clusters for global availability")
        
        # INTEGRATION REQUIREMENTS
        if request.integration_requirements:
            integrations = request.integration_requirements.lower()
            if 'api' in integrations:
                recommendations.append("Implement API rate limiting and caching for integrations")
            if 'database' in integrations:
                recommendations.append("Use connection pooling for database integrations")
            if 'third-party' in integrations:
                recommendations.append("Implement circuit breakers for third-party service calls")
        
        # TPS and LATENCY specific recommendations
        if request.latency_requirements in ["Real-time (<10ms)", "Low latency (<100ms)"]:
            if 'container' in request.deployment_preference.lower():
                recommendations.append("Use node affinity and anti-affinity for latency optimization")
                recommendations.append("Implement in-memory caching within pods")
            
            has_cache = any('cache' in s.service_name.lower() for s in services)
            if not has_cache:
                recommendations.append("Implement distributed caching (Redis/ElastiCache) for low latency")
        
        if tps_value > 10000:
            if 'container' in request.deployment_preference.lower():
                recommendations.append("Configure cluster autoscaling with appropriate node instance types")
                recommendations.append("Use horizontal pod autoscaling with custom metrics")
            elif 'serverless' in request.deployment_preference.lower():
                recommendations.append("Monitor concurrent execution limits for high throughput")
                recommendations.append("Implement connection pooling to avoid cold starts")
        
        return PillarScore(
            name="Performance",
            score=min(score, 100),
            max_score=100,
            recommendations=recommendations[:8],  # Limit to top 8 recommendations
            detected_issues=issues
        )

    def _assess_security(self, request: AssessmentRequest, services: List[ServiceDetection]) -> PillarScore:
        """Assess Security & Compliance pillar with full context"""
        score = 45  # Base score (security should start lower)
        recommendations = []
        issues = []
        
        # SECURITY REQUIREMENTS SPECIFIC
        if request.security_requirements:
            security = request.security_requirements.lower()
            
            if 'high' in security or 'enterprise' in security:
                if 'container' in request.deployment_preference.lower():
                    recommendations.append("Implement Kubernetes RBAC for fine-grained access control")
                    recommendations.append("Use network policies to segment pod communications")
                    recommendations.append("Scan container images for vulnerabilities before deployment")
                    recommendations.append("Implement pod security policies/standards")
                    
                    has_identity = any(s.generic_type == 'identity' for s in services)
                    if has_identity:
                        score += 15
                        recommendations.append("Identity services support enterprise security requirements")
                    else:
                        issues.append("Enterprise security requires identity and access management")
                        recommendations.append("Implement IAM with service accounts and RBAC")
        
        # COMPLIANCE NEEDS
        if request.compliance_needs and request.compliance_needs.strip():
            compliance = request.compliance_needs.lower()
            recommendations.append(f"Ensure compliance with {request.compliance_needs} regulations")
            
            if 'hipaa' in compliance or 'pci' in compliance or 'sox' in compliance:
                recommendations.append("Implement audit logging for all system activities")
                recommendations.append("Enable encryption at rest and in transit")
                if 'container' in request.deployment_preference.lower():
                    recommendations.append("Use admission controllers for compliance enforcement")
                    recommendations.append("Implement container runtime security monitoring")
            
            score += 10  # Bonus for addressing compliance
        
        # DATA SENSITIVITY
        if request.data_sensitivity:
            sensitivity = request.data_sensitivity.lower()
            
            if 'highly sensitive' in sensitivity or 'regulated' in sensitivity:
                recommendations.append("Implement data encryption at rest and in transit")
                recommendations.append("Use secret management for sensitive configuration")
                
                if 'container' in request.deployment_preference.lower():
                    recommendations.append("Use Kubernetes secrets with encryption at rest")
                    recommendations.append("Implement init containers for secret management")
                
                has_encryption = any(s.generic_type == 'key_management' for s in services)
                if has_encryption:
                    score += 15
                    recommendations.append("Key management services support sensitive data requirements")
                else:
                    issues.append("Highly sensitive data requires encryption and key management")
                    recommendations.append("Implement managed key management service")
        
        # DEPLOYMENT PREFERENCE SECURITY
        if 'container' in request.deployment_preference.lower():
            recommendations.append("Implement container image signing and verification")
            recommendations.append("Use minimal base images to reduce attack surface")
            recommendations.append("Configure resource quotas to prevent resource exhaustion attacks")
        
        return PillarScore(
            name="Security",
            score=min(score, 100),
            max_score=100,
            recommendations=recommendations[:8],
            detected_issues=issues
        )

    def _assess_cost(self, request: AssessmentRequest, services: List[ServiceDetection]) -> PillarScore:
        """Assess Cost Optimization pillar"""
        score = 60  # Base score
        recommendations = []
        issues = []
        
        # Check budget constraints
        if request.cost_constraints in ["Very tight budget", "Limited budget"]:
            # Check for cost-effective services
            has_serverless = any(s.generic_type == 'serverless' for s in services)
            if has_serverless:
                score += 15
                recommendations.append("Serverless computing can provide pay-per-use pricing that can reduce costs for variable workloads")
            else:
                recommendations.append("Consider serverless options for cost optimization")
        
        # Check traffic patterns for cost optimization
        if request.traffic_pattern in ["Unpredictable", "Bursty", "Seasonal"]:
            has_auto_scaling = any(s.generic_type in ['serverless', 'container'] for s in services)
            if has_auto_scaling:
                score += 10
            else:
                issues.append("Variable traffic patterns require auto-scaling for cost efficiency")
                recommendations.append("Implement auto-scaling to match capacity with demand")
        
        # Check for monitoring to optimize costs
        has_monitoring = any(s.generic_type == 'monitoring' for s in services)
        if has_monitoring:
            score += 5
            recommendations.append("Use monitoring data to identify cost optimization opportunities")
        
        # General cost recommendations
        recommendations.append("Regular review of resource utilization and rightsizing")
        recommendations.append("Implement cost allocation tags for better cost tracking")
        
        return PillarScore(
            name="Cost Optimization",
            score=min(score, 100),
            max_score=100,
            recommendations=recommendations,
            detected_issues=issues
        )

    def _assess_operational(self, request: AssessmentRequest, services: List[ServiceDetection]) -> PillarScore:
        """Assess Operational Excellence pillar with full context"""
        score = 50  # Base score
        recommendations = []
        issues = []
        
        # TEAM EXPERTISE CONSIDERATIONS
        if request.team_expertise:
            expertise = request.team_expertise.lower()
            
            if 'beginner' in expertise or 'limited' in expertise:
                if 'container' in request.deployment_preference.lower():
                    recommendations.append("Consider managed Kubernetes services (EKS, GKE, AKS)")
                    recommendations.append("Use GitOps for declarative cluster management")
                    recommendations.append("Implement comprehensive logging and observability")
                    issues.append("Limited team expertise may require managed services and training")
                else:
                    recommendations.append("Consider managed services to reduce operational overhead")
                    recommendations.append("Invest in team training and comprehensive documentation")
                    
            elif 'expert' in expertise or 'advanced' in expertise:
                score += 15
                if 'container' in request.deployment_preference.lower():
                    recommendations.append("Leverage advanced Kubernetes features like operators")
                    recommendations.append("Implement custom resource definitions (CRDs) for automation")
        
        # DEPLOYMENT PREFERENCE OPERATIONAL CONSIDERATIONS
        if 'container' in request.deployment_preference.lower():
            recommendations.append("Implement Infrastructure as Code for Kubernetes manifests")
            recommendations.append("Use Helm charts for application packaging and deployment")
            recommendations.append("Implement CI/CD pipelines with automated testing")
            
            has_monitoring = any(s.generic_type == 'monitoring' for s in services)
            if has_monitoring:
                score += 20
                recommendations.append("Monitoring supports Kubernetes operational excellence")
            else:
                issues.append("Container orchestration requires comprehensive monitoring")
                recommendations.append("Implement Kubernetes-native monitoring (Prometheus, Grafana)")
        
        # CURRENT PAIN POINTS
        if request.current_pain_points:
            pain_points = request.current_pain_points.lower()
            
            if 'deployment' in pain_points or 'manual' in pain_points:
                if 'container' in request.deployment_preference.lower():
                    recommendations.append("Automate deployments with Kubernetes rolling updates")
                    recommendations.append("Implement GitOps workflow for automated deployments")
                else:
                    recommendations.append("Implement CI/CD automation to reduce manual deployments")
            
            if 'scaling' in pain_points:
                if 'container' in request.deployment_preference.lower():
                    recommendations.append("Configure horizontal pod autoscaling to eliminate manual scaling")
                    recommendations.append("Use cluster autoscaling for node management")
            
            if 'monitoring' in pain_points:
                recommendations.append("Implement centralized logging and monitoring")
                if 'container' in request.deployment_preference.lower():
                    recommendations.append("Use distributed tracing for microservices visibility")
        
        # INTEGRATION REQUIREMENTS OPERATIONAL IMPACT
        if request.integration_requirements:
            integrations = request.integration_requirements.lower()
            if 'complex' in integrations or 'multiple' in integrations:
                recommendations.append("Implement API gateways for integration management")
                if 'container' in request.deployment_preference.lower():
                    recommendations.append("Use service mesh for complex microservices integrations")
        
        return PillarScore(
            name="Operational Excellence",
            score=min(score, 100),
            max_score=100,
            recommendations=recommendations[:8],
            detected_issues=issues
        )

    def _assess_generic_pillar(self, pillar_name: str, request: AssessmentRequest, services: List[ServiceDetection]) -> PillarScore:
        """Generic assessment for unknown pillars"""
        score = 60  # Default score
        recommendations = [f"Implement best practices for {pillar_name}"]
        issues = []
        
        return PillarScore(
            name=pillar_name,
            score=score,
            max_score=100,
            recommendations=recommendations,
            detected_issues=issues
        )

    def _generate_universal_summary(self, overall_score: int, pillar_scores: List[PillarScore], 
                                   services: List[ServiceDetection], provider: str, framework: str) -> str:
        """Generate universal cloud architecture assessment summary"""
        
        provider_name = {
            'aws': 'Amazon Web Services (AWS)',
            'azure': 'Microsoft Azure',
            'gcp': 'Google Cloud Platform (GCP)',
            'multi': 'Multi-Cloud',
            'generic': 'Cloud-Agnostic'
        }.get(provider, 'Unknown Cloud Provider')
        
        service_count = len(services)
        detected_types = set(s.generic_type for s in services)
        
        # Determine architecture pattern
        architecture_pattern = self._detect_architecture_pattern(services)
        
        summary = f"Architecture assessment completed using the {framework}. "
        summary += f"Detected {service_count} services in a {provider_name} environment, "
        summary += f"indicating a {architecture_pattern} architecture pattern. "
        
        summary += f"Overall assessment score: {overall_score}/100. "
        
        # Analyze pillar performance
        strong_pillars = [p.name for p in pillar_scores if p.score >= 80]
        weak_pillars = [p.name for p in pillar_scores if p.score < 60]
        
        if strong_pillars:
            summary += f"Strong performance in: {', '.join(strong_pillars)}. "
        
        if weak_pillars:
            summary += f"Areas needing improvement: {', '.join(weak_pillars)}. "
        
        # Architecture insights
        if 'serverless' in detected_types:
            summary += "Serverless architecture provides good scalability and cost optimization potential. "
        
        if 'load_balancer' in detected_types:
            summary += "Load balancing implementation supports high availability. "
        
        if 'monitoring' not in detected_types:
            summary += "Consider implementing comprehensive monitoring for better operational visibility. "
        
        return summary

    def _get_universal_critical_recommendations(self, request: AssessmentRequest, 
                                              services: List[ServiceDetection], 
                                              pillar_scores: List[PillarScore]) -> List[str]:
        """Generate universal critical recommendations"""
        recommendations = []
        
        # Get worst performing pillars
        weak_pillars = [p for p in pillar_scores if p.score < 60]
        
        for pillar in weak_pillars:
            if pillar.recommendations:
                recommendations.extend(pillar.recommendations[:2])  # Top 2 per pillar
        
        # Architecture-specific recommendations
        detected_types = set(s.generic_type for s in services)
        
        if 'monitoring' not in detected_types:
            recommendations.append("Implement comprehensive monitoring and alerting across all services")
        
        if 'load_balancer' not in detected_types and request.availability_sla in ["99.99%", "99.999%"]:
            recommendations.append("Add load balancing for high availability requirements")
        
        if not any(t in detected_types for t in ['serverless', 'container']) and request.traffic_pattern in ["Unpredictable", "Bursty", "Seasonal"]:
            recommendations.append("Consider auto-scaling solutions for variable traffic patterns")
        
        # Limit to top 5 critical recommendations
        return recommendations[:5]

    def _detect_architecture_pattern(self, services: List[ServiceDetection]) -> str:
        """Detect architecture pattern from services"""
        service_names = [s.service_name.lower() for s in services]
        service_types = [s.generic_type for s in services]
        
        pattern_scores = {}
        
        for pattern, keywords in self.architecture_patterns.items():
            score = 0
            for keyword in keywords:
                if any(keyword in name for name in service_names):
                    score += 1
            pattern_scores[pattern] = score
        
        # Additional logic based on service types
        if 'serverless' in service_types:
            pattern_scores['Serverless'] = pattern_scores.get('Serverless', 0) + 2
        
        if 'container' in service_types:
            pattern_scores['Microservices'] = pattern_scores.get('Microservices', 0) + 2
        
        if len(set(service_types)) > 4:
            pattern_scores['Microservices'] = pattern_scores.get('Microservices', 0) + 1
        
        best_pattern = max(pattern_scores.items(), key=lambda x: x[1])[0] if pattern_scores else "General"
        return best_pattern

    def _estimate_universal_cost_impact(self, request: AssessmentRequest, services: List[ServiceDetection]) -> str:
        """Estimate universal cost impact"""
        service_count = len(services)
        has_serverless = any(s.generic_type == 'serverless' for s in services)
        has_managed = any(s.generic_type in ['database', 'storage'] for s in services)
        
        if request.budget_range in ["Very tight budget", "Limited budget"]:
            if has_serverless:
                return "Serverless services provide pay-per-use pricing that can reduce costs for variable workloads. Estimated 20-40% cost savings possible with optimization."
            else:
                return "Consider serverless or managed services to reduce infrastructure costs. Potential 15-30% savings with right-sizing and optimization."
        
        if service_count > 10:
            return "Complex architecture may benefit from cost optimization strategies. Consider reserved instances, auto-scaling, and resource right-sizing for 10-25% cost reduction."
        
        return "Monitor resource utilization and implement cost optimization best practices. Potential 10-20% cost savings through optimization and automation."

    def _estimate_universal_performance_impact(self, request: AssessmentRequest, services: List[ServiceDetection]) -> str:
        """Estimate universal performance impact"""
        has_cache = any('cache' in s.service_name.lower() for s in services)
        has_cdn = any('cdn' in s.service_name.lower() for s in services)
        has_load_balancer = any(s.generic_type == 'load_balancer' for s in services)
        
        performance_factors = []
        
        # Convert TPS to integer safely
        try:
            tps_value = int(request.tps) if isinstance(request.tps, str) else request.tps
        except (ValueError, TypeError):
            tps_value = 0
        
        if request.latency_requirements in ["Real-time (<100ms)", "Near real-time (<1s)"]:
            if not has_cdn:
                performance_factors.append("CDN implementation could reduce latency by 30-60%")
            if not has_cache:
                performance_factors.append("Caching layer could improve response times by 40-70%")
        
        if tps_value > 1000:
            if has_load_balancer:
                performance_factors.append("Load balancing supports high throughput requirements")
            else:
                performance_factors.append("Load balancing could improve throughput by 2-5x")
        
        if not performance_factors:
            performance_factors.append("Architecture appears well-suited for current performance requirements")
        
        return ". ".join(performance_factors) + "." 

    def _generate_contextual_summary(self, overall_score: int, pillar_scores: List[PillarScore], 
                                   services: List[ServiceDetection], provider: str, framework: str, request: AssessmentRequest) -> str:
        """Generate contextual summary based on user inputs"""
        
        provider_name = {
            'aws': 'Amazon Web Services (AWS)',
            'azure': 'Microsoft Azure',
            'gcp': 'Google Cloud Platform (GCP)',
            'multi': 'Multi-Cloud',
            'generic': 'Cloud-Agnostic'
        }.get(provider, 'Unknown Cloud Provider')
        
        service_count = len(services)
        detected_types = set(s.generic_type for s in services)
        
        # Build contextual summary
        summary = f"Architecture assessment for {request.workload_type} workload using {framework}. "
        summary += f"Detected {service_count} services in a {provider_name} environment. "
        summary += f"Overall assessment score: {overall_score}/100. "
        
        # DEPLOYMENT PREFERENCE CONTEXT
        if request.deployment_preference:
            deployment = request.deployment_preference
            if 'container' in deployment.lower():
                if 'container' in detected_types:
                    summary += f"✅ Container services align with your {deployment} preference. "
                else:
                    summary += f"⚠️ No container services detected despite {deployment} preference. "
            elif 'serverless' in deployment.lower():
                if 'serverless' in detected_types:
                    summary += f"✅ Serverless services align with your {deployment} preference. "
                else:
                    summary += f"⚠️ No serverless services detected despite {deployment} preference. "
        
        # BUSINESS CRITICALITY CONTEXT
        if 'critical' in request.business_criticality.lower():
            if any(s.generic_type == 'load_balancer' for s in services):
                summary += "✅ Load balancing supports mission critical requirements. "
            else:
                summary += "⚠️ Mission critical systems need redundancy and load balancing. "
        
        # TPS CONTEXT
        try:
            tps_value = int(request.tps) if isinstance(request.tps, str) else request.tps
            if tps_value > 10000:
                if any(t in detected_types for t in ['container', 'serverless']):
                    summary += f"✅ Auto-scaling architecture supports {tps_value} TPS requirements. "
                else:
                    summary += f"⚠️ {tps_value} TPS requires auto-scaling capabilities. "
        except:
            pass
        
        # PILLAR PERFORMANCE
        strong_pillars = [p.name for p in pillar_scores if p.score >= 80]
        weak_pillars = [p.name for p in pillar_scores if p.score < 60]
        
        if strong_pillars:
            summary += f"Strong performance in: {', '.join(strong_pillars)}. "
        
        if weak_pillars:
            summary += f"Areas needing improvement: {', '.join(weak_pillars)}. "
        
        return summary

    def _get_contextual_critical_recommendations(self, request: AssessmentRequest, 
                                              services: List[ServiceDetection], 
                                              pillar_scores: List[PillarScore]) -> List[str]:
        """Generate contextual critical recommendations based on user inputs"""
        recommendations = []
        
        # Get worst performing pillars
        weak_pillars = [p for p in pillar_scores if p.score < 60]
        
        for pillar in weak_pillars:
            if pillar.recommendations:
                recommendations.extend(pillar.recommendations[:2])  # Top 2 per pillar
        
        # DEPLOYMENT PREFERENCE CRITICAL RECOMMENDATIONS
        if 'container' in request.deployment_preference.lower():
            detected_types = set(s.generic_type for s in services)
            
            if 'container' not in detected_types:
                recommendations.insert(0, f"🚨 CRITICAL: No container services detected despite {request.deployment_preference} preference - consider containerizing your workloads")
            
            if 'monitoring' not in detected_types:
                recommendations.append("🚨 CRITICAL: Implement Kubernetes-native monitoring for container orchestration")
                
            if request.availability_sla in ["99.99%", "99.999%"]:
                recommendations.append("🚨 CRITICAL: Configure Kubernetes multi-zone deployments for high availability SLA")
        
        # BUSINESS CRITICALITY CRITICAL RECOMMENDATIONS
        if 'critical' in request.business_criticality.lower():
            if not any(s.generic_type == 'load_balancer' for s in services):
                recommendations.insert(0, "🚨 CRITICAL: Mission critical systems require load balancing and redundancy")
            
            if not any(s.generic_type == 'monitoring' for s in services):
                recommendations.insert(0, "🚨 CRITICAL: Mission critical systems require 24/7 monitoring and alerting")
        
        # HIGH SECURITY REQUIREMENTS
        if 'high' in request.security_requirements.lower() or 'enterprise' in request.security_requirements.lower():
            if not any(s.generic_type == 'identity' for s in services):
                recommendations.append("🚨 CRITICAL: High security requirements need identity and access management")
        
        # HIGH TPS WITH WRONG ARCHITECTURE
        try:
            tps_value = int(request.tps) if isinstance(request.tps, str) else request.tps
            if tps_value > 10000:
                detected_types = set(s.generic_type for s in services)
                if not any(t in detected_types for t in ['container', 'serverless', 'load_balancer']):
                    recommendations.insert(0, f"🚨 CRITICAL: {tps_value} TPS requires auto-scaling architecture (containers/serverless)")
        except:
            pass
        
        # Limit to top 5 critical recommendations and prioritize user-specific ones
        return recommendations[:5]

    def _estimate_contextual_cost_impact(self, request: AssessmentRequest, services: List[ServiceDetection]) -> str:
        """Estimate cost impact based on user context"""
        service_count = len(services)
        detected_types = set(s.generic_type for s in services)
        
        cost_impact = "Cost optimization opportunities: "
        
        # DEPLOYMENT PREFERENCE COST IMPACT
        if 'container' in request.deployment_preference.lower():
            if 'container' in detected_types:
                cost_impact += "Container orchestration enables efficient resource utilization. "
                cost_impact += "Consider spot instances for non-critical workloads. "
            else:
                cost_impact += "Containerization could reduce costs by 20-40% through better resource efficiency. "
        
        # TRAFFIC PATTERN COST IMPACT
        if request.traffic_pattern in ["Bursty", "Seasonal", "Unpredictable", "Unpredictable spikes"]:
            if any(t in detected_types for t in ['serverless', 'container']):
                cost_impact += "Auto-scaling services optimize costs for variable traffic patterns. "
            else:
                cost_impact += "Auto-scaling could reduce costs by 30-50% for variable traffic. "
        
        # BUDGET CONSTRAINTS
        if 'tight' in request.budget_range.lower():
            cost_impact += "Consider managed services to reduce operational costs. "
            if 'container' in request.deployment_preference.lower():
                cost_impact += "Use Kubernetes resource quotas to control costs. "
        
        return cost_impact

    def _estimate_contextual_performance_impact(self, request: AssessmentRequest, services: List[ServiceDetection]) -> str:
        """Estimate performance impact based on user context"""
        detected_types = set(s.generic_type for s in services)
        
        performance_impact = "Performance optimization opportunities: "
        
        # DEPLOYMENT PREFERENCE PERFORMANCE
        if 'container' in request.deployment_preference.lower():
            if 'container' in detected_types:
                performance_impact += "Container orchestration enables horizontal scaling. "
                performance_impact += "Implement HPA for responsive performance scaling. "
            else:
                performance_impact += "Containerization could improve scalability by 2-5x. "
        
        # LATENCY REQUIREMENTS
        if request.latency_requirements in ["Real-time (<10ms)", "Low latency (<100ms)"]:
            if 'cache' not in [s.service_name.lower() for s in services]:
                performance_impact += "Caching layer could reduce latency by 40-70%. "
            
            if 'container' in request.deployment_preference.lower():
                performance_impact += "Node affinity optimization could improve latency by 20-30%. "
        
        # HIGH TPS REQUIREMENTS
        try:
            tps_value = int(request.tps) if isinstance(request.tps, str) else request.tps
            if tps_value > 10000:
                if 'load_balancer' in detected_types:
                    performance_impact += f"Load balancing supports {tps_value} TPS requirements. "
                else:
                    performance_impact += f"Load balancing could improve throughput for {tps_value} TPS by 2-4x. "
        except:
            pass
        
        return performance_impact 