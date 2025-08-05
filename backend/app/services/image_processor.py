import cv2
import numpy as np
from typing import List, Tuple, Dict, Optional
import os
import logging
import ssl

# Disable SSL verification for EasyOCR model downloads
ssl._create_default_https_context = ssl._create_unverified_context

# Initialize logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

try:
    import easyocr
    EASYOCR_AVAILABLE = True
    logger.info("EasyOCR successfully imported")
except ImportError:
    EASYOCR_AVAILABLE = False
    logger.warning("EasyOCR not available")

try:
    import pytesseract
    TESSERACT_AVAILABLE = True
    logger.info("Tesseract successfully imported")
except ImportError:
    TESSERACT_AVAILABLE = False
    logger.warning("Tesseract not available")

from app.models.assessment import ServiceDetection

class ImageProcessor:
    def __init__(self):
        self.EASYOCR_AVAILABLE = EASYOCR_AVAILABLE
        self.TESSERACT_AVAILABLE = TESSERACT_AVAILABLE
        
        if self.EASYOCR_AVAILABLE:
            try:
                self.easyocr_reader = easyocr.Reader(['en'])
                logger.info("EasyOCR reader initialized successfully")
            except Exception as e:
                logger.error(f"Failed to initialize EasyOCR reader: {e}")
                self.EASYOCR_AVAILABLE = False
        
        # Multi-cloud service patterns
        self.cloud_services_patterns = {
            # AWS Services
            'aws': {
                'Lambda': ['lambda', 'aws lambda', 'serverless', 'function', 'λ', 'lambda function', 'functions'],
                'DynamoDB': ['dynamodb', 'dynamo db', 'dyhamo db', 'dynamo', 'dyhamo', 'dynamo-db', 'dynamodb table'],
                'API Gateway': ['api gateway', 'apigateway', 'api', 'gateway', 'aws api gateway', 'api-gateway', 'rest api'],
                'CloudWatch': ['cloudwatch', 'cloud watch', 'cbudwatch', 'watch', 'monitoring', 'cloud-watch', 'logs'],
                'SNS': ['sns', 'simple notification', 'notification', 'notifier', 'simple notification service', 'topic'],
                'EventBridge': ['eventbridge', 'event bridge', 'events', 'event', 'event-bridge', 'eventbus'],
                'S3': ['s3', 'simple storage', 'bucket', 'storage', 's3 bucket', 'simple storage service'],
                'EC2': ['ec2', 'elastic compute', 'instance', 'vm', 'virtual machine', 'compute', 'server'],
                'RDS': ['rds', 'relational database', 'mysql', 'postgres', 'database', 'db', 'aurora'],
                'ELB': ['elb', 'load balancer', 'alb', 'nlb', 'elastic load balancer', 'application load balancer'],
                'CloudFront': ['cloudfront', 'cdn', 'distribution', 'cloud front', 'content delivery'],
                'VPC': ['vpc', 'virtual private cloud', 'network', 'private cloud', 'virtual network'],
                'IAM': ['iam', 'identity', 'access management', 'identity and access management', 'user', 'role'],
                'KMS': ['kms', 'key management', 'encryption', 'key management service', 'keys'],
                'SQS': ['sqs', 'queue', 'message queue', 'simple queue service', 'messaging'],
                'Step Functions': ['step functions', 'step function', 'stepfunctions', 'workflow', 'state machine'],
                'Kinesis': ['kinesis', 'data streams', 'streaming', 'real-time'],
                'Route 53': ['route 53', 'route53', 'dns', 'domain name'],
                'ElastiCache': ['elasticache', 'cache', 'redis', 'memcached', 'caching'],
                'Cognito': ['cognito', 'authentication', 'user pool', 'identity pool']
            },
            
            # Azure Services
            'azure': {
                'Functions': ['azure functions', 'functions', 'function app', 'serverless'],
                'Cosmos DB': ['cosmos db', 'cosmosdb', 'cosmos', 'document db'],
                'API Management': ['api management', 'apim', 'api gateway'],
                'Application Insights': ['application insights', 'app insights', 'monitoring'],
                'Event Grid': ['event grid', 'events', 'event'],
                'Service Bus': ['service bus', 'messaging', 'queue'],
                'Blob Storage': ['blob storage', 'storage account', 'blob'],
                'Virtual Machines': ['virtual machines', 'vm', 'compute'],
                'SQL Database': ['sql database', 'azure sql', 'database'],
                'Load Balancer': ['load balancer', 'lb', 'application gateway'],
                'CDN': ['cdn', 'content delivery'],
                'Virtual Network': ['virtual network', 'vnet', 'network'],
                'Key Vault': ['key vault', 'keyvault', 'secrets'],
                'Active Directory': ['active directory', 'aad', 'identity']
            },
            
            # Google Cloud Services
            'gcp': {
                'Cloud Functions': ['cloud functions', 'functions', 'gcf', 'serverless'],
                'Firestore': ['firestore', 'cloud firestore', 'document db'],
                'API Gateway': ['api gateway', 'cloud endpoints', 'api'],
                'Cloud Monitoring': ['cloud monitoring', 'stackdriver', 'monitoring'],
                'Pub/Sub': ['pubsub', 'pub/sub', 'messaging', 'queue'],
                'Eventarc': ['eventarc', 'events', 'event'],
                'Cloud Storage': ['cloud storage', 'gcs', 'bucket'],
                'Compute Engine': ['compute engine', 'gce', 'vm', 'instance'],
                'Cloud SQL': ['cloud sql', 'database', 'mysql', 'postgres'],
                'Load Balancer': ['load balancer', 'lb', 'http load balancer'],
                'Cloud CDN': ['cloud cdn', 'cdn'],
                'VPC': ['vpc', 'virtual private cloud', 'network'],
                'Cloud KMS': ['cloud kms', 'kms', 'key management'],
                'Cloud IAM': ['cloud iam', 'iam', 'identity']
            },
            
            # Generic/Multi-cloud patterns
            'generic': {
                'Container': ['container', 'docker', 'kubernetes', 'k8s', 'pod'],
                'Database': ['database', 'db', 'sql', 'nosql', 'data'],
                'API': ['api', 'rest', 'graphql', 'endpoint'],
                'Cache': ['cache', 'redis', 'memcached', 'caching'],
                'Message Queue': ['queue', 'messaging', 'message', 'broker'],
                'Load Balancer': ['load balancer', 'lb', 'proxy', 'balancer'],
                'Storage': ['storage', 'file', 'object', 'block'],
                'Network': ['network', 'vpc', 'subnet', 'gateway'],
                'Security': ['security', 'firewall', 'auth', 'identity'],
                'Monitoring': ['monitoring', 'logging', 'metrics', 'observability']
            }
        }
        
        # Cloud provider indicators
        self.cloud_indicators = {
            'aws': ['aws', 'amazon', 'lambda', 'dynamodb', 's3', 'ec2'],
            'azure': ['azure', 'microsoft', 'functions', 'cosmos', 'blob'],
            'gcp': ['gcp', 'google', 'cloud', 'firestore', 'compute engine'],
            'generic': ['docker', 'kubernetes', 'k8s', 'container']
        }

    def detect_cloud_provider(self, text: str, user_selection: str = "auto") -> str:
        """Detect cloud provider from text or use user selection"""
        if user_selection != "auto":
            return user_selection
            
        text_lower = text.lower()
        cloud_scores = {}
        
        for provider, indicators in self.cloud_indicators.items():
            score = sum(1 for indicator in indicators if indicator in text_lower)
            cloud_scores[provider] = score
        
        # Return the provider with highest score, default to generic
        if max(cloud_scores.values()) == 0:
            return 'generic'
        
        return max(cloud_scores, key=cloud_scores.get)

    def _correct_ocr_errors(self, text: str) -> str:
        """Correct common OCR errors in cloud service names"""
        corrections = {
            # Only correct obvious OCR errors, not add new services
            '53': 's3',  # Keep this as it's a clear OCR error
            'dynamo db': 'dynamodb',
            'cloud watch': 'cloudwatch',
            'api gateway': 'api gateway',
            'event bridge': 'eventbridge',
            'lambda function': 'lambda',
            # Remove overly broad corrections that add services
        }
        
        corrected_text = text.lower()
        for error, correction in corrections.items():
            corrected_text = corrected_text.replace(error, correction)
        
        logger.debug(f"OCR correction: '{text}' -> '{corrected_text}'")
        return corrected_text

    def _detect_services_from_text(self, text: str, cloud_provider: str = "auto") -> List[ServiceDetection]:
        """Detect cloud services from extracted text - very strict matching"""
        logger.debug(f"Detecting services for cloud provider: {cloud_provider}")
        logger.debug(f"Input text for analysis: '{text}'")
        
        # Apply OCR error correction first
        corrected_text = self._correct_ocr_errors(text)
        logger.debug(f"Corrected text: '{corrected_text}'")
        
        # Auto-detect cloud provider if not specified
        detected_provider = self.detect_cloud_provider(corrected_text, cloud_provider)
        logger.debug(f"Detected cloud provider: {detected_provider}")
        
        detected_services = []
        text_lower = corrected_text.lower()
        
        # Get services patterns for detected provider
        providers_to_check = [detected_provider]
        if detected_provider == 'generic':
            providers_to_check = ['aws', 'azure', 'gcp', 'generic']
        elif detected_provider == 'auto':
            providers_to_check = ['aws', 'azure', 'gcp', 'generic']
        
        service_matches = {}
        
        for provider in providers_to_check:
            if provider in self.cloud_services_patterns:
                for service_name, patterns in self.cloud_services_patterns[provider].items():
                    confidence = 0
                    match_details = []
                    
                    for pattern in patterns:
                        pattern_lower = pattern.lower()
                        
                        # VERY STRICT: Only exact word boundary matches
                        import re
                        if re.search(r'\b' + re.escape(pattern_lower) + r'\b', text_lower):
                            confidence += 0.9  # High confidence for exact word matches
                            match_details.append(f"exact_word:{pattern_lower}")
                        
                        # Special case: Only allow the S3/53 OCR correction
                        elif pattern_lower == 's3' and '53' in text_lower:
                            confidence += 0.8
                            match_details.append(f"ocr_correction:53->s3")
                        
                        # For multi-word services, allow exact phrase matches
                        elif ' ' in pattern_lower and pattern_lower in text_lower:
                            confidence += 0.8
                            match_details.append(f"exact_phrase:{pattern_lower}")
                    
                    # Only accept high confidence matches to avoid false positives
                    if confidence >= 0.7:
                        # Normalize confidence to 0-1 range
                        normalized_confidence = min(confidence, 1.0)
                        
                        # Determine service category and generic type
                        category, generic_type = self._get_service_category(service_name, provider)
                        
                        service_key = f"{service_name}_{provider}"
                        if service_key not in service_matches or service_matches[service_key].confidence < normalized_confidence:
                            service_matches[service_key] = ServiceDetection(
                                service_name=service_name,
                                cloud_provider=provider,
                                service_category=category,
                                confidence=normalized_confidence,
                                generic_type=generic_type
                            )
                            
                            logger.debug(f"Found service '{service_name}' ({provider}) with confidence {normalized_confidence:.2f}, patterns: {match_details}")
        
        # Convert to list and sort by confidence
        detected_services = list(service_matches.values())
        detected_services.sort(key=lambda x: x.confidence, reverse=True)
        
        logger.debug(f"Final detected services: {[(s.service_name, s.cloud_provider, s.confidence) for s in detected_services]}")
        return detected_services

    def _fuzzy_match_short(self, pattern: str, word: str) -> bool:
        """Fuzzy matching specifically for short service names like S3, EC2 - more conservative"""
        if len(pattern) > 4 or len(word) > 6:
            return False
            
        # Only handle very specific OCR errors, not general fuzzy matching
        ocr_mappings = {
            's3': ['53'],  # Only match 53 to S3, nothing else
            # Remove other mappings that cause false positives
        }
        
        for correct, variants in ocr_mappings.items():
            if pattern == correct and word in variants:
                return True
        
        return False

    def _get_service_category(self, service_name: str, provider: str) -> Tuple[str, str]:
        """Get service category and generic type"""
        categories = {
            # Compute services
            'Lambda': ('Compute', 'serverless'),
            'Functions': ('Compute', 'serverless'),
            'Cloud Functions': ('Compute', 'serverless'),
            'EC2': ('Compute', 'virtual_machine'),
            'Virtual Machines': ('Compute', 'virtual_machine'),
            'Compute Engine': ('Compute', 'virtual_machine'),
            'Container': ('Compute', 'container'),
            
            # Database services
            'DynamoDB': ('Database', 'nosql'),
            'Cosmos DB': ('Database', 'nosql'),
            'Firestore': ('Database', 'nosql'),
            'RDS': ('Database', 'sql'),
            'SQL Database': ('Database', 'sql'),
            'Cloud SQL': ('Database', 'sql'),
            'Database': ('Database', 'database'),
            
            # Storage services
            'S3': ('Storage', 'object_storage'),
            'Blob Storage': ('Storage', 'object_storage'),
            'Cloud Storage': ('Storage', 'object_storage'),
            'Storage': ('Storage', 'storage'),
            
            # Networking services
            'API Gateway': ('Networking', 'api_gateway'),
            'API Management': ('Networking', 'api_gateway'),
            'API': ('Networking', 'api'),
            'Load Balancer': ('Networking', 'load_balancer'),
            'VPC': ('Networking', 'network'),
            'Virtual Network': ('Networking', 'network'),
            'Network': ('Networking', 'network'),
            
            # Messaging services
            'SNS': ('Messaging', 'notification'),
            'SQS': ('Messaging', 'queue'),
            'Service Bus': ('Messaging', 'queue'),
            'Pub/Sub': ('Messaging', 'queue'),
            'Message Queue': ('Messaging', 'queue'),
            
            # Monitoring services
            'CloudWatch': ('Monitoring', 'monitoring'),
            'Application Insights': ('Monitoring', 'monitoring'),
            'Cloud Monitoring': ('Monitoring', 'monitoring'),
            'Monitoring': ('Monitoring', 'monitoring'),
            
            # Security services
            'IAM': ('Security', 'identity'),
            'Key Vault': ('Security', 'key_management'),
            'Cloud KMS': ('Security', 'key_management'),
            'KMS': ('Security', 'key_management'),
            'Active Directory': ('Security', 'identity'),
            'Cloud IAM': ('Security', 'identity'),
            'Security': ('Security', 'security'),
        }
        
        return categories.get(service_name, ('Other', 'other'))

    def _similar_strings(self, s1: str, s2: str) -> float:
        """Calculate string similarity"""
        # Check if s1 is a substring of s2
        if s1 in s2:
            return 0.8
        
        # Simple edit distance similarity
        return self._edit_distance_similarity(s1, s2)

    def _edit_distance_similarity(self, s1: str, s2: str) -> float:
        """Calculate edit distance similarity"""
        if len(s1) == 0 or len(s2) == 0:
            return 0.0
        
        # Create matrix
        matrix = [[0] * (len(s2) + 1) for _ in range(len(s1) + 1)]
        
        # Initialize matrix
        for i in range(len(s1) + 1):
            matrix[i][0] = i
        for j in range(len(s2) + 1):
            matrix[0][j] = j
        
        # Fill matrix
        for i in range(1, len(s1) + 1):
            for j in range(1, len(s2) + 1):
                if s1[i-1] == s2[j-1]:
                    cost = 0
                else:
                    cost = 1
                
                matrix[i][j] = min(
                    matrix[i-1][j] + 1,      # deletion
                    matrix[i][j-1] + 1,      # insertion
                    matrix[i-1][j-1] + cost  # substitution
                )
        
        edit_distance = matrix[len(s1)][len(s2)]
        max_len = max(len(s1), len(s2))
        
        if max_len == 0:
            return 1.0
        
        similarity = 1.0 - (edit_distance / max_len)
        return max(0.0, similarity)

    def _preprocess_for_ocr(self, image):
        """Preprocess image for better OCR results"""
        # Try multiple preprocessing strategies and use the one that extracts the most text
        strategies = []
        
        # Strategy 1: Minimal processing (resize only)
        strategy1 = image.copy()
        height, width = strategy1.shape[:2]
        if height < 800 or width < 800:
            scale = max(800/height, 800/width)
            new_width = int(width * scale)
            new_height = int(height * scale)
            strategy1 = cv2.resize(strategy1, (new_width, new_height), interpolation=cv2.INTER_CUBIC)
        strategies.append(("minimal", strategy1))
        
        # Strategy 2: Light preprocessing
        strategy2 = image.copy()
        height, width = strategy2.shape[:2]
        if height < 800 or width < 800:
            scale = max(800/height, 800/width)
            new_width = int(width * scale)
            new_height = int(height * scale)
            strategy2 = cv2.resize(strategy2, (new_width, new_height), interpolation=cv2.INTER_CUBIC)
        
        # Light noise reduction
        strategy2 = cv2.GaussianBlur(strategy2, (3, 3), 0)
        strategies.append(("light", strategy2))
        
        # Strategy 3: Original processing (more aggressive)
        strategy3 = image.copy()
        height, width = strategy3.shape[:2]
        if height < 800 or width < 800:
            scale = max(800/height, 800/width)
            new_width = int(width * scale)
            new_height = int(height * scale)
            strategy3 = cv2.resize(strategy3, (new_width, new_height), interpolation=cv2.INTER_CUBIC)
        
        # Apply Gaussian blur to reduce noise
        blurred = cv2.GaussianBlur(strategy3, (3, 3), 0)
        
        # Apply threshold
        _, thresh = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        # Morphological operations to clean up the image
        kernel = np.ones((2, 2), np.uint8)
        processed = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)
        processed = cv2.morphologyEx(processed, cv2.MORPH_OPEN, kernel)
        
        strategies.append(("aggressive", processed))
        
        # Test each strategy with a quick OCR test and return the best one
        if self.EASYOCR_AVAILABLE:
            best_strategy = None
            best_text_length = 0
            
            for name, processed_img in strategies:
                try:
                    # Quick test with EasyOCR
                    results = self.easyocr_reader.readtext(processed_img)
                    text_length = sum(len(text) for (_, text, conf) in results if conf > 0.3)
                    logger.debug(f"Strategy '{name}' extracted {text_length} characters")
                    
                    if text_length > best_text_length:
                        best_text_length = text_length
                        best_strategy = processed_img
                except Exception as e:
                    logger.debug(f"Strategy '{name}' failed: {e}")
                    continue
            
            if best_strategy is not None:
                logger.debug(f"Using best strategy with {best_text_length} characters")
                return best_strategy
        
        # Fallback to light processing if EasyOCR test fails
        logger.debug("Falling back to light processing strategy")
        return strategies[1][1]  # Return light strategy

    def _extract_text_multiple_methods(self, processed_image) -> str:
        """Extract text using multiple OCR methods"""
        texts = []
        
        # Try EasyOCR first with lower confidence threshold
        if self.EASYOCR_AVAILABLE:
            try:
                logger.debug("Using EasyOCR for text extraction")
                results = self.easyocr_reader.readtext(processed_image)
                easyocr_text = ""
                for (bbox, text, confidence) in results:
                    # Lowered confidence threshold from 0.5 to 0.3
                    if confidence > 0.3:  # More lenient threshold for better detection
                        logger.debug(f"EasyOCR found: '{text}' (confidence: {confidence:.2f})")
                        easyocr_text += text + " "
                if easyocr_text.strip():
                    texts.append(easyocr_text.strip())
                    logger.debug(f"EasyOCR extracted: '{easyocr_text.strip()}'")
            except Exception as e:
                logger.error(f"EasyOCR failed: {e}")
        
        # Try Tesseract with different configurations
        if self.TESSERACT_AVAILABLE:
            try:
                logger.debug("Using Tesseract for text extraction")
                # Try multiple Tesseract configurations
                configs = [
                    '--psm 6',  # Uniform block of text
                    '--psm 8',  # Single word
                    '--psm 7',  # Single text line
                    '--psm 11', # Sparse text
                    '--psm 12'  # Sparse text with OSD
                ]
                
                tesseract_texts = []
                for config in configs:
                    try:
                        tesseract_text = pytesseract.image_to_string(processed_image, config=config).strip()
                        if tesseract_text and len(tesseract_text) > 2:
                            tesseract_texts.append(tesseract_text)
                            logger.debug(f"Tesseract ({config}) extracted: '{tesseract_text}'")
                    except Exception as config_e:
                        logger.debug(f"Tesseract config {config} failed: {config_e}")
                        continue
                
                # Use the longest text result
                if tesseract_texts:
                    best_text = max(tesseract_texts, key=len)
                    texts.append(best_text)
                    
            except Exception as e:
                logger.error(f"Tesseract failed: {e}")
        
        # Combine all extracted texts
        combined_text = " ".join(texts)
        logger.debug(f"Combined text from all methods: '{combined_text}'")
        
        return combined_text

    async def process_image(self, file_path: str, cloud_provider: str = "auto") -> List[ServiceDetection]:
        """Process image and extract cloud services"""
        logger.debug(f"Starting to process image: {file_path}")
        
        # Check if file exists
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Image file not found: {file_path}")
        
        # Check filename for service names first
        filename = os.path.basename(file_path).lower()
        logger.debug(f"Checking filename for service names: {filename}")
        
        # Load and preprocess image
        image = cv2.imread(file_path)
        if image is None:
            raise ValueError(f"Could not load image: {file_path}")
        
        # Convert to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Preprocess for OCR
        processed_image = self._preprocess_for_ocr(gray)
        
        # Extract text
        extracted_text = self._extract_text_multiple_methods(processed_image)
        logger.debug(f"Extracted text from image: '{extracted_text}'")
        logger.debug(f"Text length: {len(extracted_text.strip())}")
        
        if not extracted_text.strip():
            logger.warning("No text extracted from image")
            return []
        
        # Detect services
        detected_services = self._detect_services_from_text(extracted_text, cloud_provider)
        logger.debug(f"Detected {len(detected_services)} services from text analysis")
        
        if detected_services:
            logger.debug("Successfully detected cloud services from image text")
        else:
            logger.warning("No cloud services detected in image")
        
        return detected_services 