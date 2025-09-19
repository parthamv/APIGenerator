# Short POC Test: Eligibility Inquiry API

## Objective
Generate a **Professional Claims Eligibility API** demonstrating AI-driven development from requirements to tests.

## Requirements
Build a healthcare eligibility inquiry system with:

**Input**: `submitterId`, `patientFirstName`, `patientLastName`, `patientDOB`, `startDate`, `endDate`, `providerId`, `procedureCode`, `claimAmount`

**Output**: `claimId`, `claimStatus`, `requestedAmount`, `approvedAmount`, `rejectCode`, `rejectReason`, `processingTimestamp`

**Business Logic**: 
1. Validate member is active with coverage
2. Verify provider exists in network
3. Check procedure coverage 
4. Calculate approved amounts
5. Return eligibility decision

## External APIs
- **Member API**: `memberId`, `firstName`, `lastName`, `dateOfBirth`, `isActive`, `coverageStartDate`, `coverageEndDate`
- **Claims API**: `claimId`, `patientId`, `providerId`, `claimAmount`, `claimDate`, `status`

## Required Deliverables
1. **OpenAPI 3.0 spec** for `/api/v1/eligibility/inquiry` endpoint
2. **Java POJOs** for all request/response models
3. **MapStruct mappers** for data transformations:
   - EligibilityRequestMapper
   - MemberApiMapper  
   - ClaimsApiMapper
   - EligibilityResponseMapper
4. **Spring Boot code** with controller, service, and business logic
5. **JUnit tests** for mappers, business logic, and API endpoints

## Test Scenarios
- Active member + valid provider + covered procedure → "Eligible"
- Inactive member → "Not Eligible" (MEMBER_INACTIVE)
- Invalid provider → "Not Eligible" (PROVIDER_NOT_FOUND)
- Uncovered procedure → "Not Eligible" (PROCEDURE_NOT_COVERED)

Generate complete Spring Boot application with MapStruct integration and comprehensive tests. 