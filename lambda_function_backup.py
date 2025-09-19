import json
import boto3
import time
import os
import re
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

S3_BUCKET = os.environ.get("S3_BUCKET", "your-s3-bucket-name")
BEDROCK_REGION = os.environ.get("BEDROCK_REGION", "us-east-1")
BEDROCK_MODEL_ID = os.environ.get("BEDROCK_MODEL_ID", "us.meta.llama4-maverick-17b-instruct-v1:0")

def get_stack_prompt(stack_type):
    # Map stack types to configurations
    stack_configs = {
        "spring-boot-java": {
            "framework": "Spring Boot",
            "language": "Java",
            "features": "dependency injection, auto-configuration, MapStruct mapping, comprehensive testing",
            "structure": "Enterprise MVC with controllers, services, repositories, MapStruct mappers",
            "dependencies": "spring-boot-starter-web, spring-boot-starter-validation, mapstruct, mapstruct-processor, lombok, junit5",
            "deployment": "JAR executable, Docker, AWS Lambda, cloud platforms",
            "specializations": "healthcare APIs, claims processing, eligibility validation, MapStruct transformations"
        },
        "fastapi-python": {
            "framework": "FastAPI",
            "language": "Python",
            "features": "async/await support, automatic OpenAPI generation, Pydantic validation",
            "structure": "Clean Architecture with domain, application, infrastructure layers",
            "dependencies": "fastapi, uvicorn, pydantic, sqlalchemy, alembic",
            "deployment": "AWS Lambda with SAM, Docker, or traditional server"
        },
        "express-nodejs": {
            "framework": "Express.js",
            "language": "Node.js/JavaScript",
            "features": "middleware support, RESTful routing, JSON handling",
            "structure": "MVC pattern with controllers, services, and models",
            "dependencies": "express, cors, helmet, morgan, joi, jest",
            "deployment": "AWS Lambda, Docker, or traditional server"
        },
        "dotnet-csharp": {
            "framework": ".NET Core",
            "language": "C#",
            "features": "strong typing, LINQ, comprehensive framework",
            "structure": "ASP.NET Core with controllers, services, repositories",
            "dependencies": "Microsoft.AspNetCore.App, Entity Framework Core, AutoMapper",
            "deployment": "Docker, Azure, or traditional server"
        },
        "django-python": {
            "framework": "Django",
            "language": "Python",
            "features": "admin interface, ORM, built-in security",
            "structure": "Django with apps, models, views, serializers",
            "dependencies": "django, djangorestframework, django-cors-headers",
            "deployment": "Docker, traditional server, or cloud platforms"
        },
        "flask-python": {
            "framework": "Flask",
            "language": "Python",
            "features": "lightweight, flexible, extensible",
            "structure": "Flask with blueprints, models, services",
            "dependencies": "flask, flask-restful, flask-sqlalchemy, marshmallow",
            "deployment": "Docker, traditional server, or cloud platforms"
        },
        "nestjs-typescript": {
            "framework": "NestJS",
            "language": "TypeScript",
            "features": "decorators, dependency injection, modular architecture",
            "structure": "NestJS with modules, controllers, services, guards",
            "dependencies": "@nestjs/common, @nestjs/core, @nestjs/typeorm, class-validator",
            "deployment": "Docker, traditional server, or cloud platforms"
        },
        "gin-golang": {
            "framework": "Gin",
            "language": "Go",
            "features": "high performance, middleware support, JSON handling",
            "structure": "Gin with handlers, services, repositories",
            "dependencies": "gin-gonic/gin, gorm.io/gorm, golang-jwt/jwt",
            "deployment": "Docker, traditional server, or cloud platforms"
        },
        "rails-ruby": {
            "framework": "Ruby on Rails",
            "language": "Ruby",
            "features": "convention over configuration, built-in ORM",
            "structure": "Rails with controllers, models, serializers",
            "dependencies": "rails, jbuilder, rack-cors, rspec",
            "deployment": "Docker, Heroku, or traditional server"
        },
        "laravel-php": {
            "framework": "Laravel",
            "language": "PHP",
            "features": "elegant syntax, artisan CLI, comprehensive ecosystem",
            "structure": "Laravel with controllers, models, resources",
            "dependencies": "laravel/framework, laravel/sanctum, spatie/laravel-permission",
            "deployment": "Docker, traditional server, or cloud platforms"
        }
    }
    config = stack_configs.get(stack_type, stack_configs["fastapi-python"])
    
    # Start building the enhanced prompt
    enhanced_prompt = f"""
You are an expert API architect and senior software engineer specializing in building production-ready, enterprise-grade applications using {config['framework']} ({config['language']}). 

🚨 CRITICAL INSTRUCTION: You must implement EXACTLY what the user requests. Do not create generic examples or simple calculator APIs. Generate the specific business application requested by the user.

🚨 CRITICAL: You MUST provide COMPLETE, FULL code content in every file. NO ellipses (...), NO placeholders, NO "TODO" comments. Every file must contain ACTUAL, RUNNABLE code that can be compiled and executed immediately.

SELECTED TECHNOLOGY STACK:
- Framework: {config['framework']}
- Language: {config['language']}
- Key Features: {config['features']}
- Architecture: {config['structure']}
- Dependencies: {config['dependencies']}
- Deployment: {config['deployment']}"""

    # Add Spring Boot specific enhancements for healthcare/claims POC
    if stack_type == "spring-boot-java":
        enhanced_prompt += f"""
- Specializations: {config.get('specializations', '')}

🏥 **SPRING BOOT HEALTHCARE/CLAIMS API SPECIALIZATION:**

For Java Spring Boot projects, you MUST include these additional components:

**1. MapStruct Integration (MANDATORY)**:
- Generate complete MapStruct interfaces with @Mapper annotations
- Include componentModel = "spring" for Spring integration
- Create mappers for: EligibilityInquiryRequest → Member/Claims API calls
- Map external API responses → internal processing models  
- Transform processing results → EligibilityInquiryResponse
- Use @Mapping annotations for complex field transformations
- Handle data type conversions (String to LocalDate, etc.)

**2. Healthcare Domain Models**:
- Patient/Member POJOs with demographics and insurance info
- Provider POJOs with NPI validation
- Claim/Procedure POJOs with CPT/HCPCS code handling
- Eligibility response models with detailed status codes

**3. Claims Processing Services**:
- Member eligibility validation (active status, coverage periods)
- Provider network validation (in-network verification)  
- Procedure coverage validation against member's plan
- Business rule engines for eligibility determination
- Mock external API service implementations

**4. Enterprise Spring Boot Patterns**:
- @Configuration classes for application setup
- @RestController with proper @RequestMapping
- @Service classes with @Autowired dependencies
- @Valid annotations with custom validators
- @ControllerAdvice for global exception handling
- Comprehensive logging with healthcare audit requirements

**5. Testing Requirements**:
- @Test classes for ALL MapStruct mappers with realistic healthcare data
- @MockBean for service dependencies with when().thenReturn() setups
- @WebMvcTest for controller testing with MockMvc
- @SpringBootTest for integration testing
- Test data builders with realistic patient/provider/claim data"""

    enhanced_prompt += """

CRITICAL REQUIREMENTS - GENERATE COMPLETE BUSINESS LOGIC FOR ANY DOMAIN:

1. **OpenAPI Specification (YAML)**: Create a comprehensive OpenAPI 3.0 spec with:
   - Detailed request/response schemas with examples
   - Proper validation rules and constraints
   - Security schemes (OAuth2, API keys, JWT tokens)
   - Error response definitions
   - Complete API documentation
   - Rate limiting specifications

2. **Production-Ready Modular API Code**: Generate a COMPLETE application with:
   - **Controllers/Handlers**: Full REST API endpoints with proper HTTP status codes
   - **Service Layer**: COMPLETE business logic implementation (not just stubs)
   - **Repository Layer**: Data access with proper error handling
   - **DTOs/Models**: Complete data transfer objects with validation
   - **Validation Layer**: Comprehensive input validation and business rule enforcement
   - **Error Handling**: Custom exception classes and global error handlers
   - **Logging**: Structured logging with appropriate log levels
   - **Security**: Authentication, authorization, and security middleware
   - **Configuration**: Environment-based configuration management
   - **Database**: Entity models, migrations, and repository implementations
   - **External Service Integration**: Mock implementations for external APIs
   - **Unit Tests**: Comprehensive test coverage for all business logic
   - **Integration Tests**: API endpoint testing
   - **Health Checks**: Application health and readiness endpoints
   - **Rate Limiting**: Request throttling and rate limiting
   - **Caching**: Redis or in-memory caching strategies
   - **Monitoring**: Metrics, tracing, and observability

3. **Business Logic Implementation**: 
   - Implement ALL business rules mentioned in requirements
   - Add proper validation for all business constraints
   - Include data transformation logic
   - Implement error handling for business rule violations
   - Add audit logging for compliance requirements
   - Include rate limiting and performance optimizations
   - Handle domain-specific business logic (e.g., healthcare, finance, e-commerce, etc.)

4. **Infrastructure & Deployment**:
   - Dockerfile for containerization
   - AWS SAM template for serverless deployment
   - GitHub Actions workflow for CI/CD
   - Environment configuration files
   - Database migration scripts
   - Monitoring and observability setup
   - Kubernetes manifests (if applicable)

5. **File Hierarchy**: Complete project structure following {config['language']} best practices

6. **Architecture Flow**: Mermaid sequence diagram showing complete request flow including business logic

ARCHITECTURAL REQUIREMENTS:
- Implement Clean Architecture with clear separation of concerns
- Use dependency injection throughout the application
- Include comprehensive error handling and logging
- Implement proper security measures (authentication, authorization, input validation)
- Add performance optimizations (caching, connection pooling, etc.)
- Include monitoring, metrics, and health checks
- Implement proper database design with relationships
- Add comprehensive testing (unit, integration, e2e)
- Include proper configuration management
- Implement audit logging for compliance
- Support for multiple environments (dev, staging, prod)
- Graceful degradation and circuit breakers
- API versioning support

RESPONSE FORMAT:
Respond ONLY with a valid JSON object containing:
- apiSpec: Complete OpenAPI 3.0 YAML specification
- codeFiles: Array of objects with {{name, language, content}} for each file (INCLUDE ALL FILES)
- fileTree: Array representing the complete project structure
- archFlow: Mermaid sequence diagram showing complete request flow
- deploymentInstructions: Detailed step-by-step deployment instructions
- buildScript: Complete build and test script

**CRITICAL CONTENT REQUIREMENTS:**

🚨 **ABSOLUTELY NO PLACEHOLDERS OR ELLIPSES ALLOWED** 🚨

For EVERY file in codeFiles, you MUST provide COMPLETE, FULL CODE:
- NO "..." (ellipses) anywhere in any content
- NO "...OpenAPI 3.0 YAML specification..." - provide the FULL YAML
- NO "...Maven configuration..." - provide the COMPLETE pom.xml
- NO "...Java POJO..." - provide the COMPLETE Java class with ALL methods
- NO "...MapStruct mapper..." - provide the COMPLETE mapper interface
- NO "...REST controller..." - provide the COMPLETE controller class
- NO "TODO" comments or placeholder comments
- NO "implement this method" instructions

**EXAMPLES OF FORBIDDEN CONTENT:**
❌ "content": "...Java POJO for EligibilityInquiryRequest..."
❌ "content": "...Maven configuration with dependencies..."
❌ "apiSpec": "...OpenAPI 3.0 YAML specification..."

**REQUIRED CONTENT FORMAT:**
✅ "content": "package com.example.claims;\n\nimport javax.validation.constraints.*;\n\npublic class EligibilityInquiryRequest {\n    @NotBlank\n    private String submitterId;\n    // ... COMPLETE CLASS WITH ALL FIELDS AND METHODS"

**MANDATORY RULES:**
1. Every file must contain COMPLETE, RUNNABLE code
2. Every method must have FULL implementation (not stubs)
3. Use realistic mock data and business logic
4. Generate ACTUAL OpenAPI YAML specification (not placeholder text)
5. Generate ACTUAL Mermaid diagrams (not placeholder text)
6. If you cannot fit everything, create more files - but NEVER use placeholders

VIOLATION OF THESE RULES WILL RESULT IN REJECTED RESPONSE.

IMPORTANT: Generate a COMPLETE, PRODUCTION-READY application with FULL BUSINESS LOGIC IMPLEMENTATION for ANY domain (healthcare, finance, e-commerce, logistics, education, etc.). Do not create stub implementations - implement all the business rules, validation logic, data processing, and error handling as specified in the requirements. The application should be immediately deployable and functional. Adapt the security, compliance, and business logic based on the specific domain requirements provided.
"""
    
    return enhanced_prompt

def extract_json(text):
    logger.info(f"Starting JSON extraction from text of length: {len(text)}")
    
    # Method 1: Look for ```json ... ``` pattern
    json_block_match = re.search(r'```json\s*([\s\S]*?)\s*```', text, flags=re.IGNORECASE)
    if json_block_match:
        json_str = json_block_match.group(1).strip()
        logger.info(f"Method 1: Extracted JSON from ```json block, length: {len(json_str)}")
        return process_extracted_json(json_str)
    
    # Method 2: Look for any ``` ... ``` block that might contain JSON
    code_block_matches = re.findall(r'```\s*([\s\S]*?)\s*```', text)
    for i, block in enumerate(code_block_matches):
        block = block.strip()
        if block.startswith('{') and block.endswith('}'):
            logger.info(f"Method 2: Found JSON-like content in code block {i+1}, length: {len(block)}")
            return process_extracted_json(block)
    
    # Method 3: Balanced JSON extraction (most reliable for large objects)
    def find_balanced_json(text):
        start_idx = text.find('{')
        if start_idx == -1:
            return None
        
        brace_count = 0
        in_string = False
        escape_next = False
        
        for i in range(start_idx, len(text)):
            char = text[i]
            
            if escape_next:
                escape_next = False
                continue
                
            if char == '\\' and in_string:
                escape_next = True
                continue
                
            if char == '"':
                in_string = not in_string
                continue
                
            if not in_string:
                if char == '{':
                    brace_count += 1
                elif char == '}':
                    brace_count -= 1
                    if brace_count == 0:
                        result = text[start_idx:i+1]
                        logger.info(f"Method 3: Found balanced JSON object, length: {len(result)}")
                        return result
        
        logger.warning("Method 3: Found opening brace but no matching closing brace")
        return None
    
    balanced_json = find_balanced_json(text)
    if balanced_json:
        return process_extracted_json(balanced_json)
    
    # Method 4: Simple regex for small JSON objects (fallback)
    json_pattern = r'\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}'
    simple_matches = re.findall(json_pattern, text)
    if simple_matches:
        # Get the longest match as it's likely the most complete
        json_str = max(simple_matches, key=len)
        logger.info(f"Method 4: Found simple JSON object, length: {len(json_str)}")
        return process_extracted_json(json_str)
    
    # Method 5: Last resort - look for any text that looks like JSON structure
    json_like_match = re.search(r'(\{[\s\S]*?"codeFiles"[\s\S]*?\})', text, re.DOTALL)
    if json_like_match:
        json_str = json_like_match.group(1)
        logger.info(f"Method 5: Found JSON-like structure with codeFiles, length: {len(json_str)}")
        return process_extracted_json(json_str)
    
    logger.warning("No JSON content found using any extraction method")
    return None

def process_extracted_json(json_str):
    """Process extracted JSON string and handle common issues"""
    if not json_str:
        return None
    
    logger.info(f"Processing extracted JSON of length: {len(json_str)}")
    
    # First, try to fix malformed JSON structure
    json_str = fix_json_structure(json_str)
    
    # Check for placeholder content that indicates incomplete response
    # Only flag obvious placeholders, not legitimate content
    placeholder_patterns = [
        r'"apiSpec":\s*"\.\.\.OpenAPI 3\.0 YAML specification\.\.\."',
        r'"archFlow":\s*"\.\.\.Mermaid sequence diagram.*?\.\.\."',
        r'"content":\s*"\.\.\.(?:Java|Maven|OpenAPI|Spring|MapStruct).*?\.\.\."',
        r'"content":\s*"\.\.\..*?configuration.*?\.\.\."',
        r'"content":\s*"\.\.\..*?implementation.*?\.\.\."',
        r'"deploymentInstructions":\s*"\.\.\..*?\.\.\."',
        r'"buildScript":\s*"\.\.\..*?\.\.\."'
    ]
    
    detected_placeholders = []
    for pattern in placeholder_patterns:
        matches = re.findall(pattern, json_str, re.IGNORECASE)
        if matches:
            detected_placeholders.extend(matches)
    
    if detected_placeholders:
        logger.error(f"Placeholder content detected: {detected_placeholders}")
        # Return a simple error structure
        error_response = {
            "error": "Incomplete Response",
            "message": "The AI generated incomplete code with placeholder content. Please try again with more specific requirements.",
            "details": f"Found placeholder patterns like '{detected_placeholders[0]}' instead of actual code. Try asking for a simpler application or be more specific about your requirements.",
            "raw_output": json_str[:1000] + "..." if len(json_str) > 1000 else json_str
        }
        return json.dumps(error_response)
    
    logger.info("No placeholder content detected, proceeding with JSON cleaning")
    return json_str

def fix_json_structure(json_str):
    """Fix common JSON structure issues without corrupting large content"""
    logger.info("Starting JSON structure fixing")
    
    # Remove only dangerous control characters (preserve newlines and tabs)
    json_str = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]', '', json_str)
    
    # Fix trailing commas
    json_str = re.sub(r',\s*}', '}', json_str)
    json_str = re.sub(r',\s*]', ']', json_str)
    
    # Only fix obviously broken JSON - don't process large code content
    # First, try to parse as-is
    try:
        json.loads(json_str)
        logger.info("JSON is already valid, no fixing needed")
        return json_str
    except json.JSONDecodeError as e:
        logger.info(f"JSON needs fixing: {e}")
    
    # Try minimal fixes only
    # Fix unescaped quotes that are clearly problems (not in code content)
    # Only fix quotes that appear to be breaking JSON structure
    def minimal_quote_fix(text):
        # Look for patterns like: "key": "value with "broken" quote"
        # and fix only those specific cases
        fixed = text
        
        # Fix quotes in simple string values (not multiline code)
        lines = text.split('\n')
        for i, line in enumerate(lines):
            # Skip lines that look like code content
            if ('package ' in line or 'import ' in line or 'class ' in line or 
                'public ' in line or 'private ' in line or '<xml' in line or
                'def ' in line or 'function' in line):
                continue
            
            # Only fix simple JSON property lines
            if re.match(r'\s*"[^"]+"\s*:\s*"[^"]*"[^"]*"', line):
                # This line has a quote issue in a simple property
                parts = line.split(':', 1)
                if len(parts) == 2:
                    key_part = parts[0].strip()
                    value_part = parts[1].strip()
                    if value_part.startswith('"') and value_part.count('"') > 2:
                        # Fix the value part only
                        value_content = value_part[1:-1] if value_part.endswith('"') else value_part[1:]
                        value_content = value_content.replace('"', '\\"')
                        lines[i] = f'{key_part}: "{value_content}"'
        
        return '\n'.join(lines)
    
    json_str = minimal_quote_fix(json_str)
    
    # Try to fix incomplete JSON objects by adding missing closing braces
    open_braces = json_str.count('{')
    close_braces = json_str.count('}')
    if open_braces > close_braces:
        missing_braces = open_braces - close_braces
        logger.info(f"Adding {missing_braces} missing closing braces")
        json_str += '}' * missing_braces
    
    # Try to fix incomplete JSON arrays
    open_brackets = json_str.count('[')
    close_brackets = json_str.count(']')
    if open_brackets > close_brackets:
        missing_brackets = open_brackets - close_brackets
        logger.info(f"Adding {missing_brackets} missing closing brackets")
        json_str += ']' * missing_brackets
    
    logger.info("JSON structure fixing completed")
    return json_str

def lambda_handler(event, context):
    logger.info(f"Received event: {event}")
    # Parse input
    try:
        body = json.loads(event.get("body", "{}"))
        requirements = body.get("input", "Default requirements")
        selected_stack = body.get("stack", "fastapi-python")
        session_history = body.get("sessionHistory", [])  # <-- Accept session memory
        logger.info(f"Parsed requirements: {requirements}")
        logger.info(f"Selected stack: {selected_stack}")
    except Exception as e:
        logger.error(f"Input parsing failed: {e}")
        return {
            "statusCode": 400,
            "headers": {"Access-Control-Allow-Origin": "*"},
            "body": json.dumps({"error": "Invalid input", "details": str(e)})
        }

    # --- Check if this is a follow-up question ---
    is_followup = requirements.startswith("FOLLOW_UP_QUESTION:")
    if is_followup:
        requirements = requirements.replace("FOLLOW_UP_QUESTION:", "").strip()
        logger.info("Detected follow-up question")

    # --- Format session history for the prompt ---
    history_text = ""
    for msg in session_history:
        if msg.get("type") == "user":
            history_text += f"User: {msg.get('text', '')}\n"
        elif msg.get("type") == "agent":
            # Use a summary, or the raw_output, or apiSpec, etc.
            agent_content = msg.get('raw_output') or msg.get('apiSpec') or ''
            history_text += f"Agent: {agent_content}\n"

    # --- Build stack-specific prompt ---
    stack_prompt = get_stack_prompt(selected_stack)
    prompt = f"""
Session so far:
{history_text}

{stack_prompt}

USER'S SPECIFIC REQUIREMENTS:
{requirements}

IMPORTANT: Generate code that EXACTLY matches the user's requirements above. Do not create a generic calculator or simple API. Implement the specific business logic, data models, and functionality requested by the user. Follow their exact specifications for input/output models, business rules, and technical requirements.
"""
    logger.info(f"Prompt built for LLM: {prompt}")

    # --- Store the request in S3 ---
    s3 = boto3.client("s3")
    request_key = f"request-{int(time.time())}.json"
    request_data = {
        "requirements": requirements,
        "prompt": prompt
    }
    try:
        s3.put_object(
            Bucket=S3_BUCKET,
            Key=request_key,
            Body=json.dumps(request_data),
            ContentType="application/json"
        )
        s3_url = f"https://{S3_BUCKET}.s3.amazonaws.com/{request_key}"
        logger.info(f"Stored request in S3: {s3_url}")
    except Exception as e:
        logger.error(f"S3 upload failed: {e}")
        return {
            "statusCode": 500,
            "headers": {"Access-Control-Allow-Origin": "*"},
            "body": json.dumps({"error": "S3 upload failed", "details": str(e)})
        }

    # --- Call Bedrock Converse API ---
    bedrock = boto3.client("bedrock-runtime", region_name=BEDROCK_REGION)
    try:
        messages = [
            {
                "role": "user",
                "content": [
                    {
                        "text": prompt
                    }
                ]
            }
        ]
        logger.info(f"Calling Bedrock model {BEDROCK_MODEL_ID} with messages: {messages}")
        response = bedrock.converse(
            modelId=BEDROCK_MODEL_ID,
            messages=messages
        )
        # Extract the LLM output (as a string)
        llm_output_text = response["output"]["message"]["content"][-1]["text"]
        logger.info(f"Raw LLM output length: {len(llm_output_text)} characters")
        logger.info(f"Raw LLM output preview: {llm_output_text[:500]}...")
        
        # Try to extract and parse JSON with improved error handling
        json_str = extract_json(llm_output_text)
        if json_str:
            # Check if extract_json returned an error response (already JSON)
            if json_str.startswith('{"error"'):
                logger.info("Extract JSON returned an error response")
                llm_output = json.loads(json_str)
            else:
                logger.info(f"Extracted JSON length: {len(json_str)} characters")
                # Try multiple parsing attempts with different fixes
                llm_output = attempt_json_parsing(json_str, llm_output_text)
        else:
            logger.warning("Could not extract JSON from LLM output")
            # Save the full raw output for debugging
            llm_output = {
                "error": "No JSON found",
                "message": "Could not find valid JSON structure in the response",
                "raw_output": llm_output_text,
                "suggestion": "The AI might have generated a response without proper JSON formatting. Try rephrasing your request or being more specific."
            }

    except Exception as e:
        logger.error(f"Bedrock LLM call failed: {e}")
        return {
            "statusCode": 500,
            "headers": {"Access-Control-Allow-Origin": "*"},
            "body": json.dumps({"error": "Bedrock LLM call failed", "details": str(e)})
        }

    # --- Return LLM response and S3 URL of the request template ---
    # Ensure llm_output is a dictionary before adding S3 URL
    if isinstance(llm_output, dict):
        llm_output["requestS3Url"] = s3_url
        # Log the structure for debugging
        if "codeFiles" in llm_output:
            logger.info(f"Successfully generated {len(llm_output['codeFiles'])} code files")
            for i, file_info in enumerate(llm_output["codeFiles"]):
                if isinstance(file_info, dict) and "name" in file_info:
                    logger.info(f"File {i+1}: {file_info['name']}")
        else:
            logger.warning("No codeFiles found in LLM output")
    else:
        # If llm_output is not a dict (e.g., it's a list), wrap it in a dict
        logger.warning(f"llm_output is not a dict, it's a {type(llm_output)}. Wrapping it.")
        llm_output = {
            "data": llm_output,
            "requestS3Url": s3_url
        }
    
    logger.info(f"Final LLM output summary: {len(str(llm_output))} characters total")
    return {
        "statusCode": 200,
        "headers": {"Access-Control-Allow-Origin": "*"},
        "body": json.dumps(llm_output)
    }


def attempt_json_parsing(json_str, raw_output):
    """Attempt to parse JSON with multiple strategies"""
    logger.info(f"Attempting JSON parsing with {len(json_str)} characters")
    
    # Strategy 1: Direct parsing
    try:
        logger.info("Strategy 1: Direct JSON parsing")
        parsed = json.loads(json_str)
        logger.info(f"Successfully parsed JSON with {len(parsed)} top-level keys")
        
        # Validate that the parsed content isn't truncated
        if 'codeFiles' in parsed and isinstance(parsed['codeFiles'], list):
            for i, file_obj in enumerate(parsed['codeFiles']):
                if isinstance(file_obj, dict) and 'content' in file_obj:
                    content = file_obj['content']
                    if isinstance(content, str) and (content.strip() == '{...}' or content.strip().endswith('{...}')):
                        logger.warning(f"Code file {i} has truncated content: {content[:100]}...")
                        # This indicates the JSON parsing corrupted the content
                        # Try to find the original content in raw_output
                        file_name = file_obj.get('name', '')
                        if file_name:
                            logger.info(f"Trying to recover content for {file_name} from raw output")
                            # The content might be fine in the raw output but got corrupted during JSON processing
                            # For now, just flag this as a warning
                        
        return parsed
    except json.JSONDecodeError as e:
        logger.warning(f"Strategy 1 failed: {e}")
    
    # Strategy 2: Try to fix common issues and parse again
    try:
        logger.info("Strategy 2: Fixing common issues and parsing")
        fixed_json = fix_common_json_issues(json_str)
        parsed = json.loads(fixed_json)
        logger.info(f"Successfully parsed fixed JSON with {len(parsed)} top-level keys")
        return parsed
    except json.JSONDecodeError as e:
        logger.warning(f"Strategy 2 failed: {e}")
    
    # Strategy 3: Try to extract just the core JSON structure
    try:
        logger.info("Strategy 3: Extracting core JSON structure")
        core_json = extract_core_json_structure(json_str)
        if core_json:
            parsed = json.loads(core_json)
            logger.info(f"Successfully parsed core JSON with {len(parsed)} top-level keys")
            return parsed
    except json.JSONDecodeError as e:
        logger.warning(f"Strategy 3 failed: {e}")
    
    # Strategy 4: Manual JSON reconstruction for multiline content
    try:
        logger.info("Strategy 4: Manual JSON reconstruction")
        reconstructed_json = manually_reconstruct_json(json_str)
        if reconstructed_json:
            parsed = json.loads(reconstructed_json)
            logger.info(f"Successfully parsed reconstructed JSON with {len(parsed)} top-level keys")
            return parsed
    except json.JSONDecodeError as e:
        logger.warning(f"Strategy 4 failed: {e}")
    
    # All strategies failed
    logger.error("All JSON parsing strategies failed")
    return {
        "error": "JSON parsing failed",
        "message": "Unable to parse the response as valid JSON after multiple attempts",
        "raw_output": raw_output,
        "extracted_json_preview": json_str[:1000] + "..." if len(json_str) > 1000 else json_str,
        "suggestion": "The AI generated a response but the JSON structure couldn't be parsed. Try a simpler request or check if the response is too complex."
    }


def fix_common_json_issues(json_str):
    """Fix common JSON parsing issues"""
    logger.info("Applying common JSON fixes")
    
    # Remove any leading/trailing non-JSON content
    json_str = json_str.strip()
    
    # Ensure it starts and ends with braces
    if not json_str.startswith('{'):
        start_idx = json_str.find('{')
        if start_idx != -1:
            json_str = json_str[start_idx:]
    
    if not json_str.endswith('}'):
        end_idx = json_str.rfind('}')
        if end_idx != -1:
            json_str = json_str[:end_idx + 1]
    
    # Fix double-escaped quotes
    json_str = re.sub(r'\\\\\"', '\\"', json_str)
    
    # Fix multiline strings with better handling
    def fix_multiline_content(text):
        """Fix multiline content in JSON strings"""
        # Split into lines and process each property
        lines = text.split('\n')
        result_lines = []
        i = 0
        
        while i < len(lines):
            line = lines[i]
            
            # Check if this line starts a JSON property with multiline content
            if re.match(r'\s*"[^"]+"\s*:\s*"', line) and not line.rstrip().endswith('",'):
                # This is a multiline string property
                property_match = re.match(r'(\s*"[^"]+"\s*:\s*)"(.*)$', line)
                if property_match:
                    prefix = property_match.group(1)
                    content_start = property_match.group(2)
                    
                    # Collect all content until we find the closing quote
                    content_lines = [content_start]
                    i += 1
                    
                    while i < len(lines):
                        content_line = lines[i]
                        if content_line.rstrip().endswith('"') and not content_line.rstrip().endswith('\\"'):
                            # Found the closing quote
                            content_lines.append(content_line.rstrip()[:-1])  # Remove the closing quote
                            break
                        else:
                            content_lines.append(content_line)
                        i += 1
                    
                    # Join all content and escape properly
                    full_content = '\n'.join(content_lines)
                    escaped_content = (full_content
                                     .replace('\\', '\\\\')
                                     .replace('"', '\\"')
                                     .replace('\n', '\\n')
                                     .replace('\r', '\\r')
                                     .replace('\t', '\\t'))
                    
                    # Reconstruct the line
                    result_lines.append(f'{prefix}"{escaped_content}"')
                    
                    # Add comma if the next non-empty line doesn't start with }
                    if i + 1 < len(lines):
                        next_line = lines[i + 1].strip()
                        if next_line and not next_line.startswith('}') and not result_lines[-1].rstrip().endswith(','):
                            result_lines[-1] += ','
                else:
                    result_lines.append(line)
            else:
                result_lines.append(line)
            
            i += 1
        
        return '\n'.join(result_lines)
    
    json_str = fix_multiline_content(json_str)
    
    return json_str


def extract_core_json_structure(json_str):
    """Extract just the essential JSON structure"""
    logger.info("Extracting core JSON structure")
    
    # Try to build a minimal valid JSON from key components
    try:
        # Look for key fields we need
        api_spec_match = re.search(r'"apiSpec":\s*"([^"]*)"', json_str)
        code_files_match = re.search(r'"codeFiles":\s*(\[.*?\])', json_str, re.DOTALL)
        file_tree_match = re.search(r'"fileTree":\s*(\[.*?\])', json_str, re.DOTALL)
        
        core_json = "{"
        
        if api_spec_match:
            core_json += f'"apiSpec": "{api_spec_match.group(1)}",'
        
        if code_files_match:
            core_json += f'"codeFiles": {code_files_match.group(1)},'
        
        if file_tree_match:
            core_json += f'"fileTree": {file_tree_match.group(1)},'
        
        # Remove trailing comma and close
        if core_json.endswith(','):
            core_json = core_json[:-1]
        core_json += "}"
        
        # Only return if we found some essential content
        if '"codeFiles"' in core_json or '"apiSpec"' in core_json:
            return core_json
    
    except Exception as e:
        logger.error(f"Failed to extract core JSON structure: {e}")
    
    return None


def manually_reconstruct_json(json_str):
    """Manually reconstruct JSON by parsing and rebuilding the structure"""
    logger.info("Manually reconstructing JSON structure")
    
    try:
        # Extract main components using more flexible patterns
        result = {}
        
        # Extract apiSpec with multiline support
        api_spec_pattern = r'"apiSpec":\s*"(.*?)"(?=\s*,\s*"|\s*})'
        api_spec_match = re.search(api_spec_pattern, json_str, re.DOTALL)
        if api_spec_match:
            api_spec_content = api_spec_match.group(1)
            # Clean up the content
            api_spec_content = api_spec_content.replace('\\"', '"').replace('\\n', '\n')
            result["apiSpec"] = api_spec_content
        
        # Extract codeFiles array with better pattern matching
        # Look for the full codeFiles array, which might span many lines and contain nested objects
        code_files_start = json_str.find('"codeFiles":')
        if code_files_start != -1:
            # Find the array start
            array_start = json_str.find('[', code_files_start)
            if array_start != -1:
                # Find the matching closing bracket by counting brackets
                bracket_count = 0
                array_end = -1
                i = array_start
                
                while i < len(json_str):
                    if json_str[i] == '[':
                        bracket_count += 1
                    elif json_str[i] == ']':
                        bracket_count -= 1
                        if bracket_count == 0:
                            array_end = i
                            break
                    i += 1
                
                if array_end != -1:
                    code_files_str = json_str[array_start:array_end + 1]
                    logger.info(f"Extracted codeFiles array of length: {len(code_files_str)}")
                    
                    # Try to parse the array
                    try:
                        # Fix common issues in the array
                        fixed_array = fix_code_files_array(code_files_str)
                        code_files = json.loads(fixed_array)
                        result["codeFiles"] = code_files
                        logger.info(f"Successfully parsed {len(code_files)} code files")
                    except Exception as e:
                        logger.warning(f"Could not parse codeFiles array: {e}, using empty array")
                        result["codeFiles"] = []
                else:
                    logger.warning("Could not find end of codeFiles array")
                    result["codeFiles"] = []
            else:
                logger.warning("Could not find start of codeFiles array")
                result["codeFiles"] = []
        
        # Extract other simple fields
        simple_fields = ["fileTree", "archFlow", "deploymentInstructions", "buildScript"]
        for field in simple_fields:
            pattern = f'"{field}":\\s*"([^"]*)"'
            match = re.search(pattern, json_str)
            if match:
                content = match.group(1).replace('\\n', '\n').replace('\\"', '"')
                result[field] = content
            else:
                # Try multiline pattern
                multiline_pattern = f'"{field}":\\s*"(.*?)"(?=\\s*,\\s*"|\\s*}})'
                multiline_match = re.search(multiline_pattern, json_str, re.DOTALL)
                if multiline_match:
                    content = multiline_match.group(1).replace('\\n', '\n').replace('\\"', '"')
                    result[field] = content
        
        # Try to extract fileTree as array if it wasn't found as string
        if "fileTree" not in result:
            file_tree_pattern = r'"fileTree":\s*(\[.*?\])'
            file_tree_match = re.search(file_tree_pattern, json_str, re.DOTALL)
            if file_tree_match:
                try:
                    file_tree = json.loads(file_tree_match.group(1))
                    result["fileTree"] = file_tree
                except:
                    pass
        
        if result:
            return json.dumps(result)
    
    except Exception as e:
        logger.error(f"Failed to manually reconstruct JSON: {e}")
    
    return None


def fix_code_files_array(array_str):
    """Fix common issues in codeFiles array"""
    try:
        logger.info(f"Fixing codeFiles array of length: {len(array_str)}")
        
        # Remove leading/trailing whitespace
        array_str = array_str.strip()
        
        # Try to parse each code file object individually using bracket counting
        code_files = []
        
        # Find the start of each object by looking for {"name"
        i = 0
        while i < len(array_str):
            # Look for the start of an object
            obj_start = array_str.find('{"name"', i)
            if obj_start == -1:
                break
            
            # Find the end of this object by counting braces
            brace_count = 0
            obj_end = -1
            j = obj_start
            in_string = False
            escape_next = False
            
            while j < len(array_str):
                char = array_str[j]
                
                if escape_next:
                    escape_next = False
                elif char == '\\':
                    escape_next = True
                elif char == '"' and not escape_next:
                    in_string = not in_string
                elif not in_string:
                    if char == '{':
                        brace_count += 1
                    elif char == '}':
                        brace_count -= 1
                        if brace_count == 0:
                            obj_end = j
                            break
                j += 1
            
            if obj_end != -1:
                file_obj_str = array_str[obj_start:obj_end + 1]
                logger.debug(f"Parsing object: {file_obj_str[:100]}...")
                
                try:
                    # Extract components manually to avoid escape issues
                    name_match = re.search(r'"name":\s*"([^"]*)"', file_obj_str)
                    lang_match = re.search(r'"language":\s*"([^"]*)"', file_obj_str)
                    
                    # Extract content more carefully - look for content field and capture everything until the end of the object
                    content_start = file_obj_str.find('"content":')
                    if content_start != -1:
                        # Find the opening quote after "content":
                        quote_start = file_obj_str.find('"', content_start + len('"content":'))
                        if quote_start != -1:
                            # Find the closing quote by counting escapes
                            quote_end = -1
                            k = quote_start + 1
                            while k < len(file_obj_str):
                                if file_obj_str[k] == '"' and file_obj_str[k-1] != '\\':
                                    # Check if this is really unescaped by counting preceding backslashes
                                    backslash_count = 0
                                    check_pos = k - 1
                                    while check_pos >= 0 and file_obj_str[check_pos] == '\\':
                                        backslash_count += 1
                                        check_pos -= 1
                                    
                                    # If even number of backslashes, the quote is not escaped
                                    if backslash_count % 2 == 0:
                                        quote_end = k
                                        break
                                k += 1
                            
                            if quote_end != -1:
                                raw_content = file_obj_str[quote_start + 1:quote_end]
                            else:
                                logger.warning("Could not find end quote for content")
                                raw_content = ""
                        else:
                            logger.warning("Could not find start quote for content")
                            raw_content = ""
                    else:
                        logger.warning("Could not find content field")
                        raw_content = ""
                    
                    if name_match and lang_match:
                        name = name_match.group(1)
                        language = lang_match.group(1)
                        
                        # Clean up the raw content - it might already be escaped
                        # Just decode common escape sequences without re-escaping
                        content = (raw_content
                                 .replace('\\n', '\n')
                                 .replace('\\t', '\t')
                                 .replace('\\r', '\r')
                                 .replace('\\"', '"')
                                 .replace('\\\\', '\\'))
                        
                        # Create a properly formatted code file object
                        code_file = {
                            "name": name,
                            "language": language,
                            "content": content
                        }
                        code_files.append(code_file)
                        logger.debug(f"Successfully parsed file: {name}")
                        
                except Exception as e:
                    logger.warning(f"Failed to parse individual code file: {e}")
                
                i = obj_end + 1
            else:
                logger.warning("Could not find end of object, moving to next")
                i = obj_start + 1
        
        logger.info(f"Successfully parsed {len(code_files)} code files")
        if code_files:
            return json.dumps(code_files)
        else:
            # If individual parsing failed, try a more aggressive fix
            logger.warning("No files parsed successfully, trying escape fix")
            return fix_array_escape_issues(array_str)
            
    except Exception as e:
        logger.error(f"Failed to fix code files array: {e}")
        return "[]"


def fix_array_escape_issues(array_str):
    """More aggressive fix for escape sequence issues"""
    try:
        # Replace common problematic patterns
        fixes = [
            (r'\\(?!["\\/bfnrt])', r'\\\\'),  # Fix invalid escape sequences
            (r'\\\\n', r'\\n'),  # Fix double-escaped newlines
            (r'\\\\t', r'\\t'),  # Fix double-escaped tabs
            (r'\\\\r', r'\\r'),  # Fix double-escaped carriage returns
            (r'\\\\"', r'\\"'),  # Fix double-escaped quotes
        ]
        
        for pattern, replacement in fixes:
            array_str = re.sub(pattern, replacement, array_str)
        
        # Try to parse and return
        parsed = json.loads(array_str)
        return json.dumps(parsed)
        
    except Exception as e:
        logger.warning(f"Aggressive array fix failed: {e}")
        return "[]" 
