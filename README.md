# API Builder Agent 🚀

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![React](https://img.shields.io/badge/react-%2320232a.svg?style=flat&logo=react&logoColor=%2361DAFB)](https://reactjs.org/)
[![AWS](https://img.shields.io/badge/AWS-%23FF9900.svg?style=flat&logo=amazon-aws&logoColor=white)](https://aws.amazon.com/)

## 🎯 Overview

**API Builder Agent** is an AI-powered, full-stack application generator that transforms business requirements into production-ready, enterprise-grade applications. Using advanced Large Language Models (LLMs) via AWS Lambda and Amazon Bedrock, the system orchestrates modular code generation for complete technology stacks including Spring Boot Java, FastAPI Python, Express.js Node.js, and more.

### 🌟 Key Features

- **🤖 AI-Powered Generation**: Leverages AWS Bedrock LLMs for intelligent code generation
- **🏗️ Full-Stack Applications**: Generates complete applications with frontend, backend, database, and deployment configurations
- **📦 Modular Architecture**: Orchestrated LLM calls for OpenAPI specs, file trees, per-file code, tests, and deployment scripts
- **🔧 Production-Ready**: Includes security, monitoring, testing, and scalability best practices
- **🚀 Multiple Tech Stacks**: Supports Spring Boot Java, FastAPI Python, Express.js Node.js, and more
- **☁️ Cloud-Native**: Built for AWS deployment with Lambda, SAM, and containerization support
- **🧪 Comprehensive Testing**: Generates unit, integration, and end-to-end tests
- **📊 Enterprise Features**: Monitoring, logging, health checks, and metrics included

## 🏗️ System Architecture

The system follows a modular, AI-orchestrated approach:

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│  React Frontend │───▶│  AWS API Gateway │───▶│  AWS Lambda     │
│  (User Input)   │    │                  │    │  (Orchestrator) │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                                         │
                       ┌─────────────────────────────────┴─────────────────────────────────┐
                       ▼                                                                   ▼
               ┌──────────────────┐                                            ┌──────────────────┐
               │  AWS Bedrock     │◀──── Parallel LLM Calls ────────────────▶ │  Code Generation │
               │  (Claude/LLMs)   │                                            │  Orchestrator    │
               └──────────────────┘                                            └──────────────────┘
                       │                                                                   │
                       ▼                                                                   ▼
        ┌──────────────────────────────────────────────────────────────────────────────────────────┐
        │                           Generated Artifacts                                           │
        ├─────────────┬─────────────┬─────────────┬─────────────┬─────────────┬─────────────────┤
        │ OpenAPI     │ File Tree   │ Source Code │ Test Files  │ Config      │ Deployment      │
        │ Spec        │ Structure   │ (Per File)  │ (Unit/Int)  │ Files       │ Scripts         │
        └─────────────┴─────────────┴─────────────┴─────────────┴─────────────┴─────────────────┘
```

## 🚀 Quick Start

### Prerequisites

- **Node.js** 16+ and npm
- **Python** 3.9+
- **AWS Account** with Bedrock access
- **Docker** (optional, for containerized deployment)

### 1. Clone the Repository

```bash
git clone https://github.com/parthamv/APIGenerator.git
cd APIGenerator
```

### 2. Frontend Setup

```bash
npm install
npm start
```

The React frontend will be available at `http://localhost:3000`

### 3. Backend Setup (AWS Lambda)

```bash
# Install Python dependencies
pip install -r requirements.txt

# Configure AWS credentials
aws configure
```

### 4. Deploy Lambda Function

```bash
# Using AWS SAM (recommended)
sam build
sam deploy --guided

# Or using the deployment helper
python deploy_helper.py api-builder-lambda aws-lambda
```

## 💻 Usage

### Web Interface

1. **Open the Application**: Navigate to `http://localhost:3000`
2. **Enter Requirements**: Describe your API requirements in natural language
3. **Select Technology Stack**: Choose from available stacks (Spring Boot, FastAPI, Express.js)
4. **Generate Code**: Click "Generate" to create your full-stack application
5. **Review & Download**: Examine the generated code and download the complete project
6. **Deploy**: Use the included deployment scripts for AWS or Docker

### Example Input

```
Create an eligibility inquiry API for healthcare insurance that:
- Accepts patient demographics and insurance information
- Validates eligibility with external providers
- Returns coverage details and limitations
- Includes proper error handling and logging
- Supports both individual and bulk inquiries
```

### Generated Output

The system generates a complete project including:
- **Backend API** with all endpoints and business logic
- **Database models** and migrations
- **Authentication & security** implementation
- **Comprehensive tests** (unit, integration, e2e)
- **Docker configuration** for containerization
- **AWS SAM templates** for serverless deployment
- **CI/CD workflows** for GitHub Actions
- **Documentation** and API specifications

## 🛠️ Technology Stacks Supported

### Backend Frameworks
- **Spring Boot Java** - Enterprise Java applications
- **FastAPI Python** - High-performance Python APIs
- **Express.js Node.js** - JavaScript/TypeScript APIs
- **ASP.NET Core** - Microsoft .NET applications

### Features Generated for Each Stack
- **Clean Architecture** with domain separation
- **Security** - OAuth2, JWT, input validation, rate limiting
- **Database Integration** - JPA/Hibernate, SQLAlchemy, Prisma
- **Caching** - Redis integration
- **Monitoring** - Health checks, metrics, distributed tracing
- **Testing** - Comprehensive test suites
- **Documentation** - OpenAPI/Swagger specifications

## 📁 Project Structure

```
api-builder-agent/
├── src/                          # React frontend source
│   ├── CodeBuilderChat.js        # Main chat interface
│   ├── FileTreeView.js           # Generated code viewer
│   ├── App.js                    # Main React application
│   └── ...
├── public/                       # Static assets
├── lambda_function.py            # AWS Lambda backend
├── deploy_helper.py              # Deployment automation
├── package.json                  # Frontend dependencies
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

## 🔧 Configuration

### Environment Variables

```bash
# AWS Configuration
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=your_access_key
AWS_SECRET_ACCESS_KEY=your_secret_key

# Application Settings
LOG_LEVEL=INFO
ENVIRONMENT=production
CORS_ORIGINS=http://localhost:3000
```

### AWS Bedrock Setup

1. **Enable Bedrock**: Ensure AWS Bedrock is available in your region
2. **Model Access**: Request access to required LLM models (Claude, etc.)
3. **IAM Permissions**: Configure appropriate IAM roles for Lambda execution

## 🧪 Testing

### Frontend Tests
```bash
npm test
```

### Backend Tests
```bash
python -m pytest tests/ -v
```

### End-to-End Tests
```bash
npm run test:e2e
```

## 🚀 Deployment Options

### 1. AWS Lambda (Serverless)
```bash
sam build
sam deploy --guided
```

### 2. Docker Containers
```bash
docker build -t api-builder-agent .
docker run -p 3000:3000 api-builder-agent
```

### 3. Kubernetes
```bash
kubectl apply -f k8s/
```

### 4. Traditional VPS/EC2
```bash
# Build frontend
npm run build

# Start backend
python lambda_function.py
```

## 📊 Monitoring & Analytics

The generated applications include:

- **Health Checks**: `/health` endpoint for application status
- **Metrics**: Prometheus metrics at `/metrics`
- **Distributed Tracing**: OpenTelemetry integration
- **Structured Logging**: JSON logs with correlation IDs
- **Performance Monitoring**: Response time and throughput metrics

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

### Development Setup

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature-name`
3. **Make your changes** and add tests
4. **Run the test suite**: `npm test && python -m pytest`
5. **Submit a pull request**

### Code Standards

- **Frontend**: ESLint, Prettier for React/JavaScript
- **Backend**: Black, Flake8 for Python
- **Documentation**: Update README and inline docs
- **Testing**: Maintain test coverage above 80%

## 🔒 Security

- **Input Validation**: All user inputs are validated and sanitized
- **Authentication**: JWT-based authentication for generated APIs
- **Authorization**: Role-based access control (RBAC)
- **Rate Limiting**: Built-in rate limiting and DDoS protection
- **Security Headers**: Comprehensive security headers in responses

## 📈 Performance

- **Code Generation**: Optimized LLM orchestration reduces generation time
- **Parallel Processing**: ThreadPoolExecutor for concurrent file generation
- **Caching**: Redis caching for frequently accessed data
- **CDN Support**: Static asset optimization and CDN integration

## 🐛 Troubleshooting

### Common Issues

1. **Lambda Timeout**: Increase timeout settings for complex generations
2. **Memory Limits**: Adjust Lambda memory allocation for large projects
3. **Bedrock Access**: Ensure proper IAM permissions and model access
4. **CORS Issues**: Configure CORS settings for frontend-backend communication

### Getting Help

- **GitHub Issues**: [Report bugs and request features](https://github.com/parthamv/APIGenerator/issues)
- **Documentation**: Check our comprehensive docs
- **Community**: Join our discussions for community support

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **AWS Bedrock** for providing powerful LLM capabilities
- **React Community** for the excellent frontend framework
- **Open Source Contributors** who make projects like this possible

---

**Built with ❤️ by the API Builder Agent Team**

For more information, visit our [GitHub repository](https://github.com/parthamv/APIGenerator) or reach out through GitHub Issues.
