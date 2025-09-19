# Professional Claims API - AI Builder Test Prompt

## Business Context
Generate a complete **Professional Claims Eligibility API** for a healthcare insurance company. This system validates claim eligibility by orchestrating calls to Member and Claims information APIs, implementing complex business rules, and returning detailed eligibility responses.

## Core Business Requirements

### Business API: Eligibility Inquiry Service

**Primary Endpoint**: `POST /api/v1/eligibility/inquiry`

**Business Logic**: 
1. Receive eligibility inquiry with patient demographics and claim details
2. Query Member API to validate patient exists and has active coverage
3. Query Claims API to validate provider and check claim history
4. Apply eligibility rules to determine coverage and approval amounts
5. Return detailed eligibility response with approval/rejection details

### Required Data Models & Field Mapping

#### Input Model: EligibilityInquiryRequest
- `submitterId` (String) - Entity submitting the inquiry
- `patientFirstName` (String) - Patient's first name
- `patientLastName` (String) - Patient's last name  
- `patientDOB` (String, YYYY-MM-DD) - Patient's date of birth
- `startDate` (String, YYYY-MM-DD) - Service start date
- `endDate` (String, YYYY-MM-DD) - Service end date
- `providerId` (String) - National Provider Identifier (NPI)
- `procedureCode` (String) - CPT/HCPCS procedure code
- `claimAmount` (BigDecimal) - Requested claim amount

#### Output Model: EligibilityInquiryResponse
- `claimId` (String) - Generated internal inquiry ID
- `claimStatus` (String) - "Eligible", "Not Eligible", "Pending Review"
- `requestedAmount` (BigDecimal) - Original requested amount
- `approvedAmount` (BigDecimal) - Approved amount (null if not eligible)
- `rejectCode` (String) - Standardized rejection code
- `rejectReason` (String) - Human-readable rejection description
- `processingTimestamp` (String, ISO 8601) - Processing timestamp
- `coverageDetails` (Object) - Coverage information breakdown

#### External API Models

**Member API Response (MemberApiResponse)**:
- `memberId` (String) - Unique member identifier
- `firstName` (String) - Member's first name
- `lastName` (String) - Member's last name
- `dateOfBirth` (String) - Member's DOB
- `gender` (String) - Member's gender
- `isActive` (boolean) - Coverage active status
- `contactInformation` (String) - Contact details
- `coverageStartDate` (String) - Coverage start date
- `coverageEndDate` (String) - Coverage end date
- `planType` (String) - Insurance plan type

**Claims API Response (ClaimApiResponse)**:
- `claimId` (String) - Historical claim ID
- `patientId` (String) - Patient identifier
- `providerId` (String) - Provider NPI
- `claimAmount` (BigDecimal) - Historical claim amount
- `claimDate` (String) - Historical claim date
- `status` (String) - Claim status
- `procedureCode` (String) - Procedure code from history

## Detailed Business Rules Implementation

### Eligibility Validation Logic
1. **Member Validation**:
   - Member must exist (firstName + lastName + DOB match)
   - Member must have active coverage (`isActive = true`)
   - Service dates must fall within coverage period
   - Return "MEMBER_NOT_FOUND" or "MEMBER_INACTIVE" if validation fails

2. **Provider Validation**:
   - Provider must exist in claims history (validate NPI)
   - Provider must be in-network (check against provider directory)
   - Return "PROVIDER_NOT_FOUND" or "PROVIDER_OUT_OF_NETWORK" if validation fails

3. **Procedure Coverage**:
   - Procedure code must be covered under member's plan
   - Check against covered procedures list
   - Apply plan-specific coverage rules
   - Return "PROCEDURE_NOT_COVERED" if validation fails

4. **Financial Validation**:
   - Check member's remaining benefits for the year
   - Apply deductibles, co-pays, and coinsurance
   - Validate claim amount against reasonable and customary charges
   - Calculate approved amount based on benefit rules

5. **Claim History Analysis**:
   - Check for duplicate claims (same patient, provider, procedure, date)
   - Validate against frequency limits (e.g., annual procedure limits)
   - Apply utilization management rules

## Required Technical Implementation

### Spring Boot Architecture
- **Controllers**: REST endpoints with proper HTTP status codes
- **Services**: Complete business logic implementation with all validation rules
- **Repositories**: Mock data access for Member and Claims APIs
- **DTOs**: Complete Java POJOs with validation annotations
- **Mappers**: MapStruct interfaces for all data transformations
- **Exception Handling**: Custom exceptions and global error handlers
- **Security**: JWT authentication and input validation
- **Configuration**: Environment-based configuration management

### MapStruct Mapping Requirements
Generate complete MapStruct mappers for:
1. `EligibilityRequestMapper` - Transform request to Member/Claims API calls
2. `MemberApiMapper` - Transform Member API response to internal models
3. `ClaimsApiMapper` - Transform Claims API response to internal models  
4. `EligibilityResponseMapper` - Transform validation results to response

### Comprehensive Testing Requirements
1. **Unit Tests** (with complete implementations):
   - Test all MapStruct mappers with realistic data
   - Test all business validation rules
   - Test exception scenarios
   - Mock all external dependencies

2. **Integration Tests**:
   - End-to-end API testing with MockMvc
   - Mock external API responses
   - Test complete request-response workflows

3. **Test Data Builders**:
   - Realistic test data (real names, dates, amounts)
   - Builder pattern for complex objects
   - Valid and invalid data scenarios

### Sample Test Scenarios
1. **Happy Path**: Active member, valid provider, covered procedure → "Eligible"
2. **Inactive Member**: Member not active → "Not Eligible" with "MEMBER_INACTIVE"
3. **Invalid Provider**: Provider not found → "Not Eligible" with "PROVIDER_NOT_FOUND"
4. **Uncovered Procedure**: Procedure not covered → "Not Eligible" with "PROCEDURE_NOT_COVERED"
5. **Insufficient Benefits**: Exceeds annual limits → "Pending Review"
6. **Duplicate Claim**: Same claim already exists → "Not Eligible" with "DUPLICATE_CLAIM"

## Expected Deliverables

### Complete Spring Boot Application
1. **Maven Configuration** (pom.xml) with all dependencies
2. **Application Properties** (application.yml) with configurations
3. **Java Models** - All POJOs with complete implementations
4. **REST Controllers** - Complete HTTP endpoint implementations
5. **Service Classes** - Complete business logic with all validation rules
6. **MapStruct Mappers** - All required data transformations
7. **Exception Classes** - Custom exceptions and error handling
8. **Test Suite** - Comprehensive unit and integration tests
9. **Dockerfile** - Container deployment configuration
10. **OpenAPI Specification** - Complete API documentation

### Code Quality Requirements
- **No Placeholders**: Every method must have complete implementation
- **Realistic Data**: Use actual healthcare data in tests (not "test", "sample")
- **Complete Validation**: Implement all business rules mentioned
- **Production Ready**: Include error handling, logging, monitoring
- **Security**: Input validation, authentication, authorization

